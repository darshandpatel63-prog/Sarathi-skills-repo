#!/usr/bin/env python3
"""
static_scan.py - fast pattern scan for risky code (SECURITY) and crash-prone code (CRASH).

Usage:
    python static_scan.py <folder-or-file> [--category security|crash|all] [--json] [--max-per-rule 15]

These are LEADS, not verdicts. A pattern hit means "go read this code",
never "this is definitely a bug". Confirm by reading the surrounding code
(and, where possible, by running it) before reporting it as a finding.
"""
import json
import os
import re
import sys
from collections import defaultdict

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "build", "dist", ".gradle",
             "Pods", ".idea", ".next", "target", "vendor", ".dart_tool", "DerivedData", "coverage"}

JS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".html"}
PY = {".py"}
PHP = {".php"}
JVM = {".java", ".kt", ".kts"}
ANDROID_XML = {".xml", ".gradle"}
SWIFT = {".swift", ".plist", ".m", ".mm"}
ANY = None

# (id, category, severity, extensions, regex, message)
R = []


def rule(rid, cat, sev, exts, rx, msg):
    R.append((rid, cat, sev, exts, re.compile(rx), msg))


# ---------------- JavaScript / TypeScript / HTML ----------------
rule("js-eval", "security", "high", JS, r"\beval\s*\(|\bnew\s+Function\s*\(", "eval/Function runs strings as code - injection risk")
rule("js-innerhtml", "security", "medium", JS, r"\.(?:inner|outer)HTML\s*=|insertAdjacentHTML\s*\(|document\.write\s*\(", "HTML injected from string - XSS if any part is user data")
rule("js-react-html", "security", "medium", JS, r"dangerouslySetInnerHTML|\bv-html\b", "Raw HTML rendering - sanitize input (e.g. DOMPurify)")
rule("js-exec", "security", "medium", JS, r"child_process|\bexecSync\s*\(|\bspawn\s*\([^)]*shell\s*:\s*true", "Shell command execution - check for user input in command")
rule("js-sql-concat", "security", "high", JS, r"(?i)(?:query|execute|raw)\s*\(\s*[`'\"]\s*(?:select|insert|update|delete)\b[^`'\"]*(?:\$\{|['\"]\s*\+)", "SQL built with string concat - use parameterized queries")
rule("js-tls-off", "security", "high", JS, r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED", "TLS certificate checking disabled")
rule("js-cors-star", "security", "medium", JS, r"Access-Control-Allow-Origin['\"]?\s*[:,]\s*['\"]\*|origin\s*:\s*['\"]\*['\"]|\bcors\(\s*\)|require\(['\"]cors['\"]\)\s*\(\s*\)", "CORS allows every origin - restrict to known origins")
rule("js-token-storage", "security", "medium", JS, r"localStorage\.(?:set|get)Item\s*\(\s*['\"][^'\"]*(?:token|jwt|auth|session)", "Auth token in localStorage is readable by any XSS - prefer HttpOnly cookie")
rule("js-jwt-none", "security", "high", JS, r"(?i)algorithms\s*:\s*\[[^\]]*none|ignoreExpiration\s*:\s*true", "JWT verification weakened")
rule("js-weak-random", "security", "low", JS, r"Math\.random\s*\(\s*\)", "Math.random is predictable - use crypto for tokens/ids/passwords")
rule("js-blank-noopener", "security", "low", JS, r"target=[\"']_blank[\"'](?![^>]*noopener)", "target=_blank without rel=noopener")
rule("js-log-secret", "security", "medium", JS, r"console\.(?:log|debug|info)\([^)]*(?:password|token|secret|apikey)", "Sensitive value written to console/logs")
rule("js-empty-catch", "crash", "medium", JS, r"catch\s*(?:\([^)]*\))?\s*\{\s*\}", "Empty catch hides errors - log or handle")
rule("js-json-parse", "crash", "low", JS, r"JSON\.parse\s*\(", "JSON.parse throws on bad input - ensure try/catch")
rule("js-exit", "crash", "low", JS, r"process\.exit\s*\(", "Hard exit - make sure it is intentional")

# ---------------- Python ----------------
rule("py-eval", "security", "high", PY, r"\b(?:eval|exec)\s*\(", "eval/exec on dynamic data is dangerous")
rule("py-pickle", "security", "high", PY, r"\b(?:pickle|marshal|shelve)\.loads?\s*\(", "Untrusted deserialization can run code")
rule("py-yaml", "security", "medium", PY, r"yaml\.load\s*\((?![^)]*SafeLoader)", "yaml.load without SafeLoader")
rule("py-shell", "security", "high", PY, r"shell\s*=\s*True|\bos\.(?:system|popen)\s*\(", "Shell execution - check for user input")
rule("py-sql", "security", "high", PY, r"(?i)\.execute(?:many)?\s*\(\s*(?:f['\"]|['\"][^'\"]*['\"]\s*(?:%|\+|\.format))", "SQL built with string formatting - use parameters")
rule("py-weak-hash", "security", "medium", PY, r"hashlib\.(?:md5|sha1)\s*\(", "Weak hash - never for passwords (use bcrypt/argon2)")
rule("py-debug", "security", "medium", PY, r"\bdebug\s*=\s*True", "Debug mode on - must be off in production")
rule("py-verify-off", "security", "high", PY, r"verify\s*=\s*False", "TLS verification disabled")
rule("py-bare-except", "crash", "low", PY, r"^\s*except\s*:\s*(?:#.*)?$", "Bare except swallows every error")
rule("py-pass-except", "crash", "medium", PY, r"^\s*except[^:]*:\s*pass\b", "Error silently ignored")

# ---------------- PHP ----------------
rule("php-sql", "security", "high", PHP, r"(?i)(?:mysqli?_query|->query|->exec)\s*\([^;]*\$_(?:GET|POST|REQUEST|COOKIE)", "User input inside SQL - use prepared statements")
rule("php-include", "security", "high", PHP, r"\b(?:include|require)(?:_once)?\s*\(?\s*\$_", "File include from user input (LFI/RFI)")
rule("php-eval", "security", "high", PHP, r"\beval\s*\(|\bunserialize\s*\(|\bextract\s*\(\s*\$_", "Dangerous function")
rule("php-md5", "security", "low", PHP, r"\b(?:md5|sha1)\s*\(", "Weak hash - use password_hash")

# ---------------- Android / JVM ----------------
rule("and-debuggable", "security", "high", ANDROID_XML, r"android:debuggable\s*=\s*\"true\"", "App is debuggable - must be false in release")
rule("and-backup", "security", "medium", ANDROID_XML, r"android:allowBackup\s*=\s*\"true\"", "allowBackup lets data be extracted via adb backup")
rule("and-cleartext", "security", "medium", ANDROID_XML, r"usesCleartextTraffic\s*=\s*\"true\"|cleartextTrafficPermitted\s*=\s*\"true\"", "Plain HTTP allowed")
rule("and-exported", "security", "info", ANDROID_XML, r"android:exported\s*=\s*\"true\"", "Exported component - verify permission + input validation")
rule("and-js-enabled", "security", "medium", JVM, r"setJavaScriptEnabled\s*\(\s*true", "WebView JS on - only load trusted content")
rule("and-js-iface", "security", "high", JVM, r"addJavascriptInterface", "JS bridge exposes native code to web content")
rule("and-world", "security", "high", JVM, r"MODE_WORLD_(?:READABLE|WRITEABLE)", "World-accessible file mode")
rule("and-ssl-proceed", "security", "high", JVM, r"handler\.proceed\s*\(\s*\)|ALLOW_ALL_HOSTNAME_VERIFIER|TrustAllCerts|trustAllCerts", "SSL errors ignored / all certs trusted")
rule("and-file-access", "security", "high", JVM, r"setAllowFileAccess\s*\(\s*true|setAllowUniversalAccessFromFileURLs\s*\(\s*true", "WebView file access enabled")
rule("and-log-secret", "security", "medium", JVM, r"Log\.[dviwe]\s*\([^)]*(?:password|token|secret|apikey)", "Sensitive value logged")
rule("and-prefs-secret", "security", "medium", JVM, r"putString\s*\(\s*\"[^\"]*(?:token|password|secret)", "Secret in SharedPreferences - use EncryptedSharedPreferences/Keystore")
rule("kt-bangbang", "crash", "medium", {".kt", ".kts"}, r"[A-Za-z0-9_\)\]]!!", "!! throws NullPointerException on null")
rule("kt-lateinit", "crash", "low", {".kt"}, r"\blateinit\s+var\b", "Uninitialized access crash if used before init")
rule("jvm-first-last", "crash", "low", JVM, r"\.(?:first|last)\s*\(\s*\)", "Throws on empty collection - use firstOrNull")
rule("jvm-parse", "crash", "low", JVM, r"Integer\.parseInt|Double\.parseDouble|Long\.parseLong|\.toInt\s*\(\s*\)|\.toDouble\s*\(\s*\)", "NumberFormatException on bad input")
rule("jvm-runblocking", "crash", "medium", JVM, r"runBlocking\s*[\{\(]|Thread\.sleep\s*\(", "Blocking call - ANR if on main thread")
rule("jvm-getactivity", "crash", "low", JVM, r"getActivity\s*\(\s*\)\s*\.|requireActivity\s*\(\s*\)|requireContext\s*\(\s*\)", "Fragment may be detached - NPE/IllegalState")
rule("jvm-asynctask", "crash", "low", JVM, r"\bAsyncTask\b", "Deprecated; leaks/crashes on config change")

# ---------------- iOS ----------------
rule("ios-ats", "security", "high", SWIFT, r"NSAllowsArbitraryLoads", "App Transport Security disabled")
rule("ios-defaults-secret", "security", "medium", SWIFT, r"UserDefaults[^\n]*(?:token|password|secret)", "Secret in UserDefaults - use Keychain")
rule("ios-try-bang", "crash", "medium", SWIFT, r"\btry!|\bas!\s", "Force try/cast crashes on failure")
rule("ios-fatal", "crash", "low", SWIFT, r"\bfatalError\s*\(", "Intentional crash - make sure it is unreachable")

# ---------------- Any language ----------------
rule("any-http", "security", "low", ANY, r"http://(?!localhost|127\.0\.0\.1|10\.0\.2\.2|10\.|192\.168\.|schemas\.|www\.w3\.org|ns\.adobe|xmlns|maven|developer\.android)[a-zA-Z0-9.\-]+", "Plain http:// URL - use https")
rule("any-sec-todo", "security", "low", ANY, r"(?i)\b(?:TODO|FIXME|HACK|XXX)\b.*(?:security|auth|password|validate|sanitize|encrypt)", "Unfinished security work noted in comment")
rule("any-infinite", "crash", "low", ANY, r"while\s*\(\s*true\s*\)|while\s+True\s*:|for\s*\(\s*;\s*;\s*\)", "Infinite loop - confirm exit condition / sleep")

TEXT_EXT_HINT = JS | PY | PHP | JVM | ANDROID_XML | SWIFT | {".json", ".yml", ".yaml", ".toml", ".properties", ".env", ".rb", ".go", ".rs", ".dart", ".cs", ".c", ".cpp", ".h", ".sh", ".gradle"}


def iter_files(target):
    if os.path.isfile(target):
        yield target
        return
    for dp, dn, fn in os.walk(target):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            yield os.path.join(dp, f)


def scan(target, cat):
    hits = []
    for path in iter_files(target):
        ext = os.path.splitext(path)[1].lower()
        if ext not in TEXT_EXT_HINT:
            continue
        try:
            if os.path.getsize(path) > 1_500_000:
                continue
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
        except OSError:
            continue
        rel = os.path.relpath(path, target) if os.path.isdir(target) else path
        for i, line in enumerate(lines, 1):
            if len(line) > 1500:
                continue
            for rid, rcat, sev, exts, rx, msg in R:
                if cat != "all" and rcat != cat:
                    continue
                if exts is not None and ext not in exts:
                    continue
                if rx.search(line):
                    hits.append({"rule": rid, "category": rcat, "severity": sev, "file": rel.replace(os.sep, "/"),
                                 "line": i, "message": msg, "code": line.strip()[:140]})
    return hits


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Pattern scan for risky / crash-prone code (leads, not verdicts).")
    ap.add_argument("target", help="folder or file")
    ap.add_argument("--category", choices=["security", "crash", "all"], default="all")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-per-rule", type=int, default=15)
    a = ap.parse_args()
    hits = scan(a.target, a.category)
    cap = a.max_per_rule
    if a.json:
        print(json.dumps(hits, indent=2))
        return
    if not hits:
        print("No pattern hits. (Pattern scanning is shallow - this is NOT proof of safety.)")
        return
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    by_rule = defaultdict(list)
    for h in hits:
        by_rule[h["rule"]].append(h)
    groups = sorted(by_rule.values(), key=lambda g: (order[g[0]["severity"]], g[0]["rule"]))
    print(f"Pattern hits: {len(hits)} across {len(groups)} rule(s)  [leads, not verdicts]\n")
    for g in groups:
        h0 = g[0]
        print(f"[{h0['severity'].upper():6}] [{h0['category']}] {h0['rule']}: {h0['message']}  ({len(g)} hit(s))")
        for h in g[:cap]:
            print(f"    {h['file']}:{h['line']}   {h['code']}")
        if len(g) > cap:
            print(f"    ... {len(g) - cap} more")
        print()


if __name__ == "__main__":
    main()
