#!/usr/bin/env python3
"""
security_regression_map.py - find (and optionally run) the security regression
cases affected by a code change.

Usage:
    python security_regression_map.py <project-dir> [options]

Options:
    --map PATH        Regression map (default: <project>/security/REGRESSION_MAP.json)
    --changed F [F..] Changed files (relative to the project). Overrides git.
    --base REF        Compare against a git ref (default: HEAD). Includes
                      uncommitted and untracked files.
    --all             Treat every case as affected (nightly full run).
    --run             Execute the tests of affected cases + baseline.
    --json            Machine-readable output.

Exit codes:
    0  success (no failures, no unmapped sensitive changes)
    1  one or more tests failed
    2  usage error / missing or invalid map
    3  tests passed (or not run) but security-sensitive files changed that no
       case covers - extend the map

Map format: see references/security-regression.md. Tests are commands that exit
non-zero on failure. They run WITHOUT a shell (arguments split with shlex), in
the project directory. Only run maps from projects you trust - the map is code.
A test entry of "manual" is listed but never executed.
"""

import json
import os
import re
import shlex
import subprocess
import sys

# Files that are security-sensitive by name/location. A change that matches one
# of these but is covered by no case is reported as "unmapped".
SENSITIVE_HINTS = [
    r"(^|/)auth", r"(^|/)session", r"(^|/)token", r"(^|/)login", r"(^|/)otp",
    r"(^|/)guards?(/|\.|$)", r"(^|/)polic(y|ies)", r"(^|/)rls", r"(^|/)roles?(/|\.|$)",
    r"crypto", r"(^|/)keys?(/|\.)", r"secret", r"\.env",
    r"payment", r"billing", r"purchase", r"entitlement", r"webhook", r"receipt",
    r"permission", r"AndroidManifest\.xml$", r"Info\.plist$", r"\.entitlements$",
    r"(^|/)manifest\.json$", r"msix", r"flatpak", r"snap(craft)?\.yaml$",
    r"cors", r"helmet", r"pinning", r"deep-?link", r"webview", r"ipc",
    r"(^|/)migrations?/", r"schema", r"data_map\.md$",
    r"upload", r"archive", r"unzip|zip", r"parser?",
    r"rate-?limit", r"quota", r"abuse", r"fraud", r"kill-?switch", r"feature-?flag",
    r"(^|/)updater?", r"(^|/)ota", r"rollout",
    r"(^|/)dockerfile", r"docker-compose", r"\.github/workflows/", r"(^|/)\.gitlab-ci",
    r"package-lock\.json$", r"yarn\.lock$", r"pnpm-lock\.yaml$", r"pubspec\.lock$",
    r"poetry\.lock$", r"requirements.*\.txt$", r"go\.sum$", r"Cargo\.lock$",
    r"Podfile\.lock$", r"gradle\.lockfile$", r"build\.gradle", r"eas\.json$",
]
SENSITIVE_RX = [re.compile(p, re.I) for p in SENSITIVE_HINTS]
SKIP_PARTS = ("node_modules/", ".git/", "build/", "dist/", ".expo/", "__pycache__/")


def glob_to_regex(pattern: str) -> re.Pattern:
    """Translate a glob with ** support into a regex (paths use '/')."""
    i, n, out = 0, len(pattern), ""
    while i < n:
        c = pattern[i]
        if c == "*":
            if pattern[i:i + 3] == "**/":
                out += "(?:.*/)?"
                i += 3
                continue
            if pattern[i:i + 2] == "**":
                out += ".*"
                i += 2
                continue
            out += "[^/]*"
        elif c == "?":
            out += "[^/]"
        else:
            out += re.escape(c)
        i += 1
    return re.compile("^" + out + "$")


def norm(path: str) -> str:
    path = path.replace("\\", "/")
    while path.startswith("./"):
        path = path[2:]
    return path


def git_changed(project: str, base: str):
    def run(args):
        r = subprocess.run(["git", "-C", project] + args, capture_output=True, text=True)
        return r.returncode, r.stdout
    code, out = run(["rev-parse", "--is-inside-work-tree"])
    if code != 0:
        return None
    files = set()
    for args in (["diff", "--name-only", base], ["ls-files", "--others", "--exclude-standard"]):
        c, o = run(args)
        if c == 0:
            files.update(line.strip() for line in o.splitlines() if line.strip())
    return sorted(files)


def load_map(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read regression map {path}: {e}", file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, dict) or not isinstance(data.get("cases", []), list):
        print("Invalid map: expected an object with a 'cases' list.", file=sys.stderr)
        sys.exit(2)
    for case in data.get("cases", []):
        if "id" not in case or "paths" not in case or "tests" not in case:
            print(f"Invalid case (needs id, paths, tests): {case}", file=sys.stderr)
            sys.exit(2)
    return data


def as_cmds(tests):
    if isinstance(tests, str):
        tests = [tests]
    return [t for t in tests if isinstance(t, str)]


def run_tests(project: str, commands, timeout=900):
    results = {}
    for cmd in commands:
        if cmd.strip().lower() == "manual":
            results[cmd] = ("MANUAL", "needs a human check")
            continue
        try:
            r = subprocess.run(shlex.split(cmd), cwd=project, capture_output=True,
                               text=True, timeout=timeout)
            status = "PASS" if r.returncode == 0 else "FAIL"
            tail = (r.stdout + r.stderr).strip().splitlines()[-8:]
            results[cmd] = (status, "\n".join(tail))
        except FileNotFoundError:
            results[cmd] = ("FAIL", "command not found (is the tool installed?)")
        except subprocess.TimeoutExpired:
            results[cmd] = ("FAIL", f"timed out after {timeout}s")
    return results


def main():
    argv = sys.argv[1:]
    if not argv or argv[0].startswith("--"):
        print(__doc__)
        sys.exit(2)
    project = os.path.abspath(argv[0])
    opts = {"map": None, "changed": None, "base": "HEAD", "all": False, "run": False, "json": False}
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--map":
            opts["map"] = argv[i + 1]; i += 2
        elif a == "--base":
            opts["base"] = argv[i + 1]; i += 2
        elif a == "--changed":
            i += 1
            opts["changed"] = []
            while i < len(argv) and not argv[i].startswith("--"):
                opts["changed"].append(norm(argv[i])); i += 1
        elif a in ("--all", "--run", "--json"):
            opts[a[2:]] = True; i += 1
        else:
            print(f"Unknown option {a}", file=sys.stderr); sys.exit(2)

    if not os.path.isdir(project):
        print(f"Not a directory: {project}", file=sys.stderr); sys.exit(2)
    map_path = opts["map"] or os.path.join(project, "security", "REGRESSION_MAP.json")
    data = load_map(map_path)

    if opts["all"]:
        changed = []
    elif opts["changed"] is not None:
        changed = opts["changed"]
    else:
        changed = git_changed(project, opts["base"])
        if changed is None:
            print("Not a git repository: pass --changed <files> or --all.", file=sys.stderr)
            sys.exit(2)
    changed = [c for c in changed if not any(("/" + c).find("/" + p) != -1 for p in SKIP_PARTS)]

    compiled = [(case, [glob_to_regex(p) for p in case.get("paths", [])]) for case in data["cases"]]
    affected, covered_files = [], set()
    for case, rxs in compiled:
        hit = [f for f in changed if any(rx.match(f) for rx in rxs)]
        if opts["all"] or hit or case.get("always"):
            affected.append((case, hit))
        covered_files.update(hit)

    unmapped = [f for f in changed
                if f not in covered_files and any(rx.search(f) for rx in SENSITIVE_RX)]

    commands = []
    for entry in data.get("baseline", []):
        commands += as_cmds(entry.get("tests", []))
    for case, _ in affected:
        commands += as_cmds(case.get("tests", []))
    commands = list(dict.fromkeys(commands))  # unique, keep order

    results = run_tests(project, commands) if opts["run"] else {}
    failed = [c for c, (s, _) in results.items() if s == "FAIL"]

    if opts["json"]:
        print(json.dumps({
            "changed": changed,
            "affected": [{"id": c["id"], "title": c.get("title", ""), "files": h,
                          "tests": as_cmds(c.get("tests", []))} for c, h in affected],
            "baseline": [b.get("id") for b in data.get("baseline", [])],
            "unmapped_sensitive": unmapped,
            "results": {c: {"status": s, "output": o} for c, (s, o) in results.items()},
        }, indent=2))
    else:
        print(f"Changed files: {len(changed)}" + ("  (full run)" if opts["all"] else ""))
        if not affected:
            print("Affected cases: none (baseline checks still apply)")
        for case, hit in affected:
            print(f"- {case['id']}: {case.get('title', '')}")
            for f in hit[:5]:
                print(f"    changed: {f}")
            for t in as_cmds(case.get("tests", [])):
                print(f"    test: {t}")
        if data.get("baseline"):
            print("Baseline: " + ", ".join(f"{b.get('id')}" for b in data["baseline"]))
        if unmapped:
            print("\nUNMAPPED security-sensitive changes (add/extend a case):")
            for f in unmapped:
                print(f"  ! {f}")
        if opts["run"]:
            print("\nResults:")
            for cmd, (status, out) in results.items():
                print(f"  [{status}] {cmd}")
                if status == "FAIL" and out:
                    print("      " + out.replace("\n", "\n      "))
        else:
            print("\n(Not run. Add --run to execute the tests.)")

    if failed:
        sys.exit(1)
    if unmapped:
        sys.exit(3)
    sys.exit(0)


if __name__ == "__main__":
    main()
