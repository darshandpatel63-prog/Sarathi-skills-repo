#!/usr/bin/env python3
"""
inspect_package.py - quick structural inspection of an .apk / .aab / .ipa / .zip / .jar or a project folder.

Usage:
    python inspect_package.py <file-or-folder> [--json]

What it does:
  * ZIP safety: path traversal entries (zip-slip), suspicious compression ratio (zip bomb)
  * Sensitive files shipped inside the package (.env, keystores, private keys, DB dumps, .git)
  * APK: native ABIs (missing arm64-v8a = crash/not-installable on 64-bit devices), dex count, signature files,
         best-effort parse of the binary AndroidManifest.xml (debuggable, allowBackup, cleartext, exported
         components, permissions, AdMob App ID meta-data)
  * Project folders / zips: detects the stack and suggests build / test / audit commands

The built-in manifest parser is BEST-EFFORT. If aapt2 / apkanalyzer / androguard exists, prefer those
and treat this output as a quick first look.
"""
import json
import os
import re
import struct
import sys
import zipfile

SENSITIVE = [
    (r"(^|/)\.env(\.[A-Za-z]+)?$", "Environment file shipped in package"),
    (r"\.(pem|p12|pfx|jks|keystore)$", "Key / certificate / keystore shipped in package"),
    (r"(^|/)id_(rsa|dsa|ecdsa|ed25519)$", "SSH private key"),
    (r"(^|/)\.git/", ".git folder shipped (source + history leak)"),
    (r"\.(sql|sqlite|sqlite3|bak|dump)$", "Database / backup file shipped"),
    (r"serviceAccount.*\.json$", "Service-account credentials"),
    (r"(^|/)(Thumbs\.db|\.DS_Store)$", "Junk file"),
    (r"\.(map)$", "Source map (reveals original source)"),
]

STACKS = [
    ("package.json", "Node / JavaScript", ["npm ci", "npm run build", "npm test", "npm audit"]),
    ("requirements.txt", "Python", ["pip install -r requirements.txt", "pytest", "pip-audit", "bandit -r ."]),
    ("pyproject.toml", "Python", ["pip install -e .", "pytest", "pip-audit", "bandit -r ."]),
    ("pom.xml", "Java / Maven", ["mvn -q test", "mvn dependency-check:check"]),
    ("build.gradle", "Gradle / Android / JVM", ["./gradlew assembleDebug", "./gradlew lint test"]),
    ("build.gradle.kts", "Gradle / Android / JVM", ["./gradlew assembleDebug", "./gradlew lint test"]),
    ("pubspec.yaml", "Flutter / Dart", ["flutter pub get", "flutter analyze", "flutter test"]),
    ("composer.json", "PHP / Composer", ["composer install", "composer audit"]),
    ("Gemfile", "Ruby", ["bundle install", "bundle exec rake test", "bundle audit"]),
    ("go.mod", "Go", ["go vet ./...", "go test ./...", "govulncheck ./..."]),
    ("Cargo.toml", "Rust", ["cargo clippy", "cargo test", "cargo audit"]),
    ("Dockerfile", "Docker", ["hadolint Dockerfile"]),
    ("index.html", "Static website", ["open in headless browser, check console errors"]),
    ("Podfile", "iOS / CocoaPods", ["pod install", "xcodebuild test"]),
    ("Package.swift", "Swift package", ["swift build", "swift test"]),
]

# ------------------------------------------------------------------ binary AndroidManifest parser
RES_ID_NAMES = {
    0x0101000F: "debuggable", 0x01010010: "exported", 0x01010003: "name",
    0x0101020C: "minSdkVersion", 0x01010270: "targetSdkVersion", 0x01010280: "allowBackup",
    0x010104EC: "usesCleartextTraffic", 0x0101021B: "versionCode", 0x0101021C: "versionName",
    0x01010001: "label", 0x01010024: "value", 0x01010025: "resource",
}


def _read_len16(data, pos):
    n = struct.unpack_from("<H", data, pos)[0]
    if n & 0x8000:
        n = ((n & 0x7FFF) << 16) | struct.unpack_from("<H", data, pos + 2)[0]
        return n, pos + 4
    return n, pos + 2


def _read_len8(data, pos):
    n = data[pos]
    if n & 0x80:
        n = ((n & 0x7F) << 8) | data[pos + 1]
        return n, pos + 2
    return n, pos + 1


def _string_pool(data, off):
    _, hsize, size, count, _style, flags, str_start, _ss = struct.unpack_from("<HHIIIIII", data, off)
    utf8 = bool(flags & 0x100)
    offs = struct.unpack_from(f"<{count}I", data, off + hsize)
    base = off + str_start
    out = []
    for o in offs:
        p = base + o
        try:
            if utf8:
                _, p = _read_len8(data, p)  # char count
                blen, p = _read_len8(data, p)
                out.append(data[p:p + blen].decode("utf-8", "replace"))
            else:
                n, p = _read_len16(data, p)
                out.append(data[p:p + n * 2].decode("utf-16-le", "replace"))
        except Exception:
            out.append("")
    return out


def parse_axml(data):
    """Return a list of ('start', tag, {attr: value}) / ('end', tag, None) events."""
    typ, hsize, _ = struct.unpack_from("<HHI", data, 0)
    if typ != 0x0003:
        raise ValueError("not binary XML")
    off = hsize
    strings, resmap, events = [], [], []

    def sname(idx):
        if 0 <= idx < len(strings) and strings[idx]:
            return strings[idx]
        if 0 <= idx < len(resmap) and resmap[idx] in RES_ID_NAMES:
            return RES_ID_NAMES[resmap[idx]]
        return f"#{idx}"

    while off + 8 <= len(data):
        ctype, chsize, csize = struct.unpack_from("<HHI", data, off)
        if csize < 8 or off + csize > len(data) + 8:
            break
        if ctype == 0x0001:
            strings = _string_pool(data, off)
        elif ctype == 0x0180:
            n = (csize - chsize) // 4
            resmap = list(struct.unpack_from(f"<{n}I", data, off + chsize))
        elif ctype == 0x0102:
            base = off + 16
            _ns, name, a_start, a_size, a_count = struct.unpack_from("<iiHHH", data, base)
            attrs = {}
            ap = base + a_start
            for _ in range(a_count):
                _ans, aname, raw, _tsize, _r0, dtype, ddata = struct.unpack_from("<iiiHBBI", data, ap)
                key = sname(aname)
                if dtype == 0x03:
                    val = strings[raw] if 0 <= raw < len(strings) else (strings[ddata] if ddata < len(strings) else "")
                elif dtype == 0x12:
                    val = ddata != 0
                elif dtype in (0x10, 0x11):
                    val = ddata
                elif dtype == 0x01:
                    val = f"@0x{ddata:08x}"
                else:
                    val = ddata
                attrs[key] = val
                ap += a_size if a_size else 20
            events.append(("start", sname(name), attrs))
        elif ctype == 0x0103:
            _ns, name = struct.unpack_from("<ii", data, off + 16)
            events.append(("end", sname(name), None))
        off += csize
    return events


def analyze_manifest(events):
    info = {"package": None, "versionName": None, "minSdk": None, "targetSdk": None, "permissions": [],
            "application": {}, "components": [], "meta": {}}
    stack = []
    current = None
    for kind, tag, attrs in events:
        if kind == "start":
            if tag == "manifest":
                info["package"] = attrs.get("package")
                info["versionName"] = attrs.get("versionName")
            elif tag == "uses-sdk":
                info["minSdk"] = attrs.get("minSdkVersion")
                info["targetSdk"] = attrs.get("targetSdkVersion")
            elif tag in ("uses-permission", "uses-permission-sdk-23"):
                if attrs.get("name"):
                    info["permissions"].append(attrs["name"])
            elif tag == "application":
                info["application"] = {k: attrs.get(k) for k in ("debuggable", "allowBackup", "usesCleartextTraffic", "name") if k in attrs}
            elif tag in ("activity", "activity-alias", "service", "receiver", "provider"):
                current = {"type": tag, "name": attrs.get("name"), "exported": attrs.get("exported"), "intent_filter": False}
                info["components"].append(current)
            elif tag == "intent-filter" and current is not None:
                current["intent_filter"] = True
            elif tag == "meta-data" and attrs.get("name"):
                info["meta"][attrs["name"]] = attrs.get("value", attrs.get("resource"))
            stack.append(tag)
        else:
            if stack:
                stack.pop()
            if tag in ("activity", "activity-alias", "service", "receiver", "provider"):
                current = None
    return info


# ------------------------------------------------------------------ analysis
def zip_checks(z, out):
    infos = z.infolist()
    total_c = sum(i.compress_size for i in infos) or 1
    total_u = sum(i.file_size for i in infos)
    out["entries"] = len(infos)
    out["compressed_bytes"] = total_c
    out["uncompressed_bytes"] = total_u
    ratio = total_u / total_c
    if ratio > 100 or total_u > 2 * 1024 ** 3:
        out["warnings"].append(f"Very high expansion ratio ({ratio:.0f}x, {total_u/1024**2:.0f} MB uncompressed) - possible zip bomb. Do NOT blindly extract.")
    for i in infos:
        n = i.filename
        if n.startswith("/") or ".." in n.replace("\\", "/").split("/"):
            out["warnings"].append(f"Path-traversal entry (zip-slip): {n}")
        for pat, why in SENSITIVE:
            if re.search(pat, n, re.I):
                out["sensitive_files"].append(f"{n}  <- {why}")
                break
    return infos


def apk_checks(z, infos, out):
    names = [i.filename for i in infos]
    abis = sorted({n.split("/")[1] for n in names if n.startswith("lib/") and n.count("/") >= 2})
    dex = [n for n in names if re.fullmatch(r"classes\d*\.dex", n)]
    out["apk"] = {"abis": abis, "dex_files": len(dex),
                  "signature_files": [n for n in names if n.startswith("META-INF/") and n.endswith((".RSA", ".DSA", ".EC", ".SF"))]}
    if abis and "arm64-v8a" not in abis:
        out["warnings"].append(f"Native libs only for {abis}: no arm64-v8a -> crashes / install failure on 64-bit-only devices; Google Play also requires 64-bit.")
    if "x86" in abis and "x86_64" not in abis and "arm64-v8a" in abis:
        out["notes"].append("x86 present without x86_64 (emulator-only impact, usually fine).")
    if not out["apk"]["signature_files"]:
        out["notes"].append("No v1 signature files in META-INF (could be v2/v3-only signed, or unsigned = not installable).")
    # multidex note is added after the manifest is parsed (needs minSdk)
    if "AndroidManifest.xml" in names:
        try:
            events = parse_axml(z.read("AndroidManifest.xml"))
            m = analyze_manifest(events)
            out["manifest"] = m
            app = m["application"]
            if app.get("debuggable") is True:
                out["warnings"].append("android:debuggable=true -> anyone can attach a debugger / read app data. Release builds must be false.")
            if app.get("allowBackup") is True:
                out["notes"].append("allowBackup=true (data extractable via adb backup on older Android).")
            if app.get("usesCleartextTraffic") is True:
                out["notes"].append("usesCleartextTraffic=true (plain HTTP allowed).")
            try:
                if m["targetSdk"] is not None and int(m["targetSdk"]) < 33:
                    out["warnings"].append(f"targetSdk={m['targetSdk']} is old; Play Store requires a recent target and newer Android versions enforce stricter behaviour (permission, exported, background limits).")
            except (TypeError, ValueError):
                pass
            risky_exported = [c for c in m["components"] if c["exported"] is True]
            implicit = [c for c in m["components"] if c["exported"] is None and c["intent_filter"]]
            if risky_exported:
                out["notes"].append(f"{len(risky_exported)} explicitly exported component(s): " + ", ".join(c["name"] or "?" for c in risky_exported[:8]) + " - verify each validates input / needs a permission.")
            if implicit:
                out["warnings"].append(f"{len(implicit)} component(s) with intent-filter but no android:exported (breaks install on Android 12+ / implicitly exported on older): " + ", ".join(c["name"] or "?" for c in implicit[:8]))
            try:
                if len(dex) > 1 and m["minSdk"] is not None and int(m["minSdk"]) < 21:
                    out["notes"].append(f"{len(dex)} dex files and minSdk={m['minSdk']} (<21): multidex support library must be enabled or the app crashes on old devices.")
            except (TypeError, ValueError):
                pass
            if "com.google.android.gms.ads.APPLICATION_ID" not in m["meta"] and any(n.startswith("com/google/android/gms/ads") for n in names):
                out["warnings"].append("Ads SDK classes present but no com.google.android.gms.ads.APPLICATION_ID meta-data -> the app crashes at launch with the Google Mobile Ads SDK.")
            dangerous = [p for p in m["permissions"] if any(x in p for x in ("READ_SMS", "SEND_SMS", "RECORD_AUDIO", "CAMERA", "ACCESS_FINE_LOCATION", "READ_CONTACTS", "READ_CALL_LOG", "MANAGE_EXTERNAL_STORAGE", "SYSTEM_ALERT_WINDOW", "REQUEST_INSTALL_PACKAGES"))]
            if dangerous:
                out["notes"].append("Sensitive permissions requested: " + ", ".join(p.split(".")[-1] for p in dangerous) + " - confirm each is really needed and requested at runtime with a rationale.")
        except Exception as e:  # best effort only
            out["notes"].append(f"Could not parse binary manifest ({e.__class__.__name__}). Use aapt2/apkanalyzer/androguard instead.")


def detect_stack(names):
    base = {os.path.basename(n) for n in names}
    found = []
    for fname, label, cmds in STACKS:
        if fname in base:
            found.append({"detected": label, "marker": fname, "suggested_commands": cmds})
    return found


def inspect(path):
    out = {"target": path, "type": None, "warnings": [], "notes": [], "sensitive_files": [], "stacks": []}
    if os.path.isdir(path):
        out["type"] = "folder"
        names = []
        for dp, dn, fn in os.walk(path):
            dn[:] = [d for d in dn if d not in {"node_modules", ".git", "venv", ".venv", "__pycache__"}]
            for f in fn:
                rel = os.path.relpath(os.path.join(dp, f), path).replace(os.sep, "/")
                names.append(rel)
                for pat, why in SENSITIVE:
                    if re.search(pat, rel, re.I):
                        out["sensitive_files"].append(f"{rel}  <- {why}")
                        break
        out["entries"] = len(names)
        if os.path.isdir(os.path.join(path, ".git")):
            out["notes"].append(".git present - check history for committed secrets (git log -p | grep -i key).")
        out["stacks"] = detect_stack(names)
        return out
    if not zipfile.is_zipfile(path):
        out["type"] = "unknown (not a zip-based package or folder)"
        return out
    ext = os.path.splitext(path)[1].lower()
    with zipfile.ZipFile(path) as z:
        infos = zip_checks(z, out)
        names = [i.filename for i in infos]
        if ext == ".apk" or "AndroidManifest.xml" in names and "classes.dex" in names:
            out["type"] = "apk"
            apk_checks(z, infos, out)
        elif ext == ".aab" or "base/manifest/AndroidManifest.xml" in names:
            out["type"] = "aab"
            out["notes"].append("AAB uses a protobuf manifest. Use bundletool (bundletool build-apks / dump manifest) for manifest analysis.")
            abis = sorted({n.split("/")[2] for n in names if "/lib/" in n and n.count("/") >= 3})
            out["apk"] = {"abis": abis}
        elif ext == ".ipa":
            out["type"] = "ipa"
            plist = [n for n in names if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", n)]
            out["notes"].append("IPA found. Check Info.plist for NSAppTransportSecurity, URL schemes and usage-description strings." + (f" ({plist[0]})" if plist else ""))
        else:
            out["type"] = "zip"
        out["stacks"] = detect_stack(names)
        if not out["stacks"] and out["type"] == "zip":
            out["notes"].append("No known project marker found at any depth - list the archive to find the entry point.")
    return out


def render(o):
    print(f"Target : {o['target']}\nType   : {o['type']}")
    if "entries" in o:
        extra = ""
        if "uncompressed_bytes" in o:
            extra = f"  ({o['uncompressed_bytes']/1024**2:.1f} MB uncompressed)"
        print(f"Entries: {o['entries']}{extra}")
    if "apk" in o:
        a = o["apk"]
        print(f"ABIs   : {a.get('abis') or 'none (pure Java/Kotlin)'}   dex: {a.get('dex_files', '-')}")
    if "manifest" in o:
        m = o["manifest"]
        print(f"Package: {m['package']}  v{m['versionName']}  minSdk={m['minSdk']} targetSdk={m['targetSdk']}")
        print(f"Perms  : {len(m['permissions'])}  Components: {len(m['components'])}  (parsed best-effort)")
    for title, key in (("WARNINGS", "warnings"), ("SENSITIVE FILES", "sensitive_files"), ("NOTES", "notes")):
        if o.get(key):
            print(f"\n{title}")
            for x in o[key][:40]:
                print(f"  - {x}")
    if o.get("stacks"):
        print("\nSTACK / SUGGESTED COMMANDS")
        for s in o["stacks"]:
            print(f"  * {s['detected']} ({s['marker']}): " + " ; ".join(s["suggested_commands"]))


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Inspect an APK/AAB/IPA/ZIP/JAR or project folder.")
    ap.add_argument("target")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not os.path.exists(a.target):
        print(f"Not found: {a.target}")
        sys.exit(2)
    res = inspect(a.target)
    if a.json:
        print(json.dumps(res, indent=2, default=str))
    else:
        render(res)


if __name__ == "__main__":
    main()
