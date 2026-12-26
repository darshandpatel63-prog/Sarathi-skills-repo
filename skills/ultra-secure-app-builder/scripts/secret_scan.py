#!/usr/bin/env python3
"""
secret_scan.py - quick defensive scan of an app project for leaked secrets
and risky mobile/backend settings. Values are masked in the output.

Usage:
    python secret_scan.py <project-dir> [--json]

Exit code: 0 = no HIGH/MEDIUM findings, 1 = findings need fixing.
This is a fast first line of defence, NOT a replacement for gitleaks/trufflehog
in CI. Always rotate any secret that is found.
"""

import json
import os
import re
import sys

SKIP_DIRS = {
    ".git", "node_modules", "build", "dist", ".expo", ".next", "Pods",
    "__pycache__", ".venv", "venv", ".gradle", "DerivedData", "coverage",
}
SKIP_EXT = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg", ".ttf", ".otf",
    ".woff", ".woff2", ".mp3", ".mp4", ".mov", ".zip", ".gz", ".jar", ".aab",
    ".apk", ".ipa", ".so", ".a", ".lock", ".pdf",
}
MAX_BYTES = 1_500_000

# (name, severity, regex)
PATTERNS = [
    ("Private key block", "HIGH", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("AWS access key id", "HIGH", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", "MEDIUM", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Stripe live secret key", "HIGH", re.compile(r"\b[sr]k_live_[0-9A-Za-z]{16,}\b")),
    ("Razorpay live key secret", "HIGH", re.compile(r"rzp_live_[0-9A-Za-z]{10,}")),
    ("Anthropic API key", "HIGH", re.compile(r"\bsk-ant-[A-Za-z0-9\-_]{20,}")),
    ("OpenAI-style API key", "HIGH", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9\-_]{32,}")),
    ("GitHub token", "HIGH", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Slack token", "HIGH", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("Twilio-style SID/auth", "MEDIUM", re.compile(r"\bSK[0-9a-fA-F]{32}\b")),
    ("Firebase/GCP service account", "HIGH", re.compile(r'"type"\s*:\s*"service_account"')),
    ("JWT-looking token", "MEDIUM", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    ("DB URL with password", "HIGH", re.compile(r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^\s:@/]+:[^\s@/]{3,}@[^\s]+")),
    (
        "Hard-coded credential assignment",
        "MEDIUM",
        re.compile(
            r"""(?ix)
            \b(?:api[_-]?key|secret|passwd|password|private[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret)
            \b\s*[:=]\s*['"][^'"\s]{12,}['"]"""
        ),
    ),
]

PLACEHOLDER_HINTS = (
    "your_", "your-", "<", "example", "changeme", "placeholder", "xxxx", "dummy",
    "fake", "test_", "replace", "process.env", "${", "todo", "000000",
)

# Public-prefixed env names that look like secrets (bundled into the app!)
PUBLIC_PREFIX_SECRET = re.compile(
    r"\b(EXPO_PUBLIC_|NEXT_PUBLIC_|VITE_|REACT_APP_)[A-Z0-9_]*(SECRET|PRIVATE|PASSWORD|SERVICE_ROLE|TOKEN)[A-Z0-9_]*",
    re.I,
)

RISKY_CONFIG = [
    ("Android backup enabled", "MEDIUM", re.compile(r'android:allowBackup\s*=\s*"true"'), (".xml",)),
    ("Android cleartext traffic allowed", "MEDIUM", re.compile(r'usesCleartextTraffic\s*=\s*"true"'), (".xml",)),
    ("Android debuggable in manifest", "HIGH", re.compile(r'android:debuggable\s*=\s*"true"'), (".xml",)),
    ("iOS ATS arbitrary loads allowed", "MEDIUM", re.compile(r"NSAllowsArbitraryLoads</key>\s*<true/>"), (".plist",)),
    ("Wildcard CORS", "MEDIUM", re.compile(r"""(?:origin|Access-Control-Allow-Origin)['"]?\s*[:=,]\s*['"]\*['"]"""), (".js", ".ts", ".py", ".json")),
    ("Possible SQL built by string concat", "MEDIUM", re.compile(r"""(?i)\b(?:select|insert|update|delete)\b[^;\n]{0,80}['"]\s*\+\s*\w+|\bf['"](?:select|insert|update|delete)\b[^'"]*\{"""), (".js", ".ts", ".py")),
    ("Token stored in AsyncStorage/localStorage", "MEDIUM", re.compile(r"""(?:AsyncStorage|localStorage)\.setItem\(\s*['"][^'"]*(?:token|jwt|session|refresh)[^'"]*['"]""", re.I), (".js", ".jsx", ".ts", ".tsx")),
    ("JWT 'none' algorithm or verification disabled", "HIGH", re.compile(r"""(?i)algorithms?\s*[:=]\s*\[?\s*['"]none['"]|ignoreExpiration\s*:\s*true|verify\s*=\s*False"""), (".js", ".ts", ".py")),
    ("TLS verification disabled", "HIGH", re.compile(r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0|verify\s*=\s*False"), (".js", ".ts", ".py")),
]

ENV_FILE = re.compile(r"^\.env(\..+)?$")


def mask(value: str) -> str:
    value = value.strip()
    if len(value) <= 8:
        return "*" * len(value)
    return value[:4] + "*" * (min(len(value), 24) - 8) + value[-4:]


def looks_placeholder(text: str) -> bool:
    low = text.lower()
    return any(h in low for h in PLACEHOLDER_HINTS)


def read_text(path: str):
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return None
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return None


def gitignore_lines(root: str):
    path = os.path.join(root, ".gitignore")
    text = read_text(path)
    return [l.strip() for l in text.splitlines()] if text else []


def scan(root: str):
    findings = []
    ignore = gitignore_lines(root)
    env_ignored = any(l in (".env", ".env*", ".env.*", "*.env") for l in ignore)
    has_git = os.path.isdir(os.path.join(root, ".git"))
    if not os.path.isfile(os.path.join(root, ".gitignore")):
        findings.append(("MEDIUM", "No .gitignore at project root", ".gitignore", 0, ""))

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root)
            ext = os.path.splitext(name)[1].lower()

            # Sensitive files that should not exist in the repo
            if ENV_FILE.match(name) and name != ".env.example" and not name.endswith(".example"):
                sev = "MEDIUM" if env_ignored else "HIGH"
                note = "listed in .gitignore" if env_ignored else "NOT in .gitignore"
                findings.append((sev, f"Env file present ({note})", rel, 0, ""))
            if ext in (".jks", ".keystore", ".p12", ".pfx", ".pem") or name in ("google-services.json", "GoogleService-Info.plist"):
                if name in ("google-services.json", "GoogleService-Info.plist"):
                    findings.append(("LOW", "Firebase client config file (public by design, but needs security rules + key restrictions)", rel, 0, ""))
                else:
                    findings.append(("HIGH", "Key/certificate/keystore file inside project", rel, 0, ""))

            if ext in SKIP_EXT:
                continue
            text = read_text(path)
            if text is None:
                continue

            is_example = name.endswith(".example") or "example" in name.lower() or name.lower().startswith("readme")
            for lineno, line in enumerate(text.splitlines(), 1):
                if len(line) > 2000:
                    continue
                for label, sev, rx in PATTERNS:
                    m = rx.search(line)
                    if not m:
                        continue
                    if is_example or looks_placeholder(line):
                        continue
                    findings.append((sev, f"Possible secret: {label}", rel, lineno, mask(m.group(0))))
                    break
                pm = PUBLIC_PREFIX_SECRET.search(line)
                if pm and not is_example:
                    findings.append(("HIGH", "Secret-like variable has a PUBLIC prefix (bundled into the app)", rel, lineno, pm.group(0)))
                for label, sev, rx, exts in RISKY_CONFIG:
                    if ext in exts and rx.search(line):
                        findings.append((sev, label, rel, lineno, ""))
    return findings


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__)
        sys.exit(2)
    findings = scan(os.path.abspath(args[0]))
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    findings.sort(key=lambda f: (order[f[0]], f[2], f[3]))

    if as_json:
        print(json.dumps([
            {"severity": s, "issue": i, "file": f, "line": l, "sample": v}
            for s, i, f, l, v in findings
        ], indent=2))
    else:
        if not findings:
            print("No findings. Still run gitleaks/trufflehog in CI and review manually.")
        for s, issue, f, l, v in findings:
            loc = f"{f}:{l}" if l else f
            extra = f"  [{v}]" if v else ""
            print(f"[{s}] {issue} -> {loc}{extra}")
        high = sum(1 for f in findings if f[0] == "HIGH")
        med = sum(1 for f in findings if f[0] == "MEDIUM")
        print(f"\nSummary: {high} HIGH, {med} MEDIUM, {len(findings) - high - med} LOW")
        if high or med:
            print("Fix these, and ROTATE any real secret that was exposed.")
    sys.exit(1 if any(f[0] in ("HIGH", "MEDIUM") for f in findings) else 0)


if __name__ == "__main__":
    main()
