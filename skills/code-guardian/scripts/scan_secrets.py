#!/usr/bin/env python3
"""
scan_secrets.py - find likely hard-coded secrets in a project folder.

Usage:
    python scan_secrets.py <folder> [--json] [--max-mb 2]

Notes:
  * Values are MASKED in the output on purpose (first 4 chars only), so the
    report itself never leaks a secret.
  * Results are LEADS, not verdicts. Open the file and confirm before claiming.
"""
import json
import math
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "build", "dist",
             ".gradle", "Pods", ".idea", ".next", "target", "vendor", ".dart_tool",
             "DerivedData", ".cache", "coverage"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg", ".mp3", ".mp4",
            ".wav", ".ogg", ".ttf", ".otf", ".woff", ".woff2", ".eot", ".pdf", ".zip",
            ".gz", ".tar", ".jar", ".aar", ".apk", ".aab", ".so", ".dll", ".exe", ".class",
            ".dex", ".bin", ".lock", ".map", ".min.js", ".psd", ".ai", ".unity3d", ".pak"}

# (name, regex, severity)
RULES = [
    ("AWS access key id", r"\bAKIA[0-9A-Z]{16}\b", "high"),
    ("Google API key", r"\bAIza[0-9A-Za-z_\-]{35}\b", "medium"),
    ("GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{36,}\b", "critical"),
    ("Slack token", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}\b", "high"),
    ("Stripe live key", r"\b[sr]k_live_[0-9a-zA-Z]{16,}\b", "critical"),
    ("Private key block", r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY", "critical"),
    ("Credentials inside URL", r"[a-zA-Z][a-zA-Z0-9+.\-]*://[^/\s:@'\"]{2,}:[^/\s:@'\"]{3,}@[^/\s'\"]+", "high"),
    ("JWT token", r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}", "medium"),
]
GENERIC = re.compile(
    r"""(?ix)\b(api[_-]?key|secret|passwd|password|pwd|token|auth[_-]?key|client[_-]?secret|private[_-]?key)\b
        ["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
PLACEHOLDER = re.compile(
    r"(?i)(example|changeme|change_me|your[_-]|xxxx|<.*>|\$\{|process\.env|os\.environ|getenv|"
    r"placeholder|dummy|sample|test|lorem|\*{4,}|todo|insert|replace|secret_here|password123$)")

SENSITIVE_FILES = [
    (r"(^|/)\.env(\.[a-z]+)?$", "Environment file (should not be committed)"),
    (r"\.(pem|p12|pfx|jks|keystore)$", "Key/certificate/keystore file in project"),
    (r"(^|/)id_(rsa|dsa|ecdsa|ed25519)$", "SSH private key"),
    (r"(^|/)google-services\.json$", "Firebase config (check API key restrictions + security rules)"),
    (r"(^|/)GoogleService-Info\.plist$", "Firebase iOS config (check restrictions + rules)"),
    (r"serviceAccount.*\.json$", "Service-account credentials"),
    (r"(^|/)credentials\.json$", "Credentials file"),
    (r"\.(sql|sqlite|sqlite3|db|bak|dump)$", "Database / backup file in project"),
]


def entropy(s):
    if not s:
        return 0.0
    freq = {c: s.count(c) for c in set(s)}
    return -sum((n / len(s)) * math.log2(n / len(s)) for n in freq.values())


def mask(v):
    return f"{v[:4]}...({len(v)} chars)"


def scan(root, max_bytes):
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            for pat, why in SENSITIVE_FILES:
                if re.search(pat, rel, re.I):
                    findings.append({"file": rel, "line": 0, "rule": why, "severity": "medium",
                                     "sample": "(file name match)"})
            ext = os.path.splitext(fn)[1].lower()
            if ext in SKIP_EXT:
                continue
            try:
                if os.path.getsize(path) > max_bytes:
                    continue
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    for i, line in enumerate(f, 1):
                        if len(line) > 2000:
                            continue
                        for name, rx, sev in RULES:
                            m = re.search(rx, line)
                            if m:
                                findings.append({"file": rel, "line": i, "rule": name,
                                                 "severity": sev, "sample": mask(m.group(0))})
                        g = GENERIC.search(line)
                        if g:
                            val = g.group(2)
                            if not PLACEHOLDER.search(val) and not PLACEHOLDER.search(line) \
                                    and entropy(val) >= 2.8:
                                findings.append({"file": rel, "line": i,
                                                 "rule": f"Hard-coded '{g.group(1)}' value",
                                                 "severity": "medium", "sample": mask(val)})
            except (OSError, UnicodeError):
                continue
    return findings


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Find likely hard-coded secrets (values are masked).")
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-mb", type=float, default=2.0)
    a = ap.parse_args()
    results = scan(a.folder, int(a.max_mb * 1024 * 1024))
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    results.sort(key=lambda r: (order.get(r["severity"], 9), r["file"], r["line"]))
    if a.json:
        print(json.dumps(results, indent=2))
        return
    if not results:
        print("No obvious secrets found by pattern matching (this does NOT prove there are none).")
        return
    print(f"Possible secrets: {len(results)} lead(s)  [values masked]\n")
    for r in results:
        loc = f"{r['file']}:{r['line']}" if r["line"] else r["file"]
        print(f"[{r['severity'].upper():8}] {loc}\n           {r['rule']}  ->  {r['sample']}")


if __name__ == "__main__":
    main()
