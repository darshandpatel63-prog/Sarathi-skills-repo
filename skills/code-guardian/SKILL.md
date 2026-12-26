---
name: code-guardian
description: All-in-one code safety net for ANY app, website, web app, game, script, APK or ZIP. Runs a security checkup, code-error/bug review, crash analysis, and a red-team style attack and bypass simulation (role-based agents attacking the user's OWN code), then explains every finding and fixes it. Also does ads integration (AdMob/AdSense), ideas and suggestions, and security advice based on the project plan or app type. Use this skill BEFORE every coding task - writing new code, editing or improving old code, debugging, refactoring, reviewing, planning - and whenever the user mentions security, hack, vulnerability, bypass, crash, force close, ANR, bug, error, not working, .apk, .aab, .zip, ads, AdMob, AdSense, even if they never say "security".
---

# Code Guardian

One skill that guards every coding job: **check → attack-test → fix → verify → explain**.
It works on source folders, pasted code, `.zip`, `.apk`/`.aab`/`.ipa`, and web apps running locally.

## Why this skill exists (read once, then act)
Users want code that is safe, does not crash, and actually works - not a pile of warnings. So:
- Be **useful first**: find real problems, explain them simply, and fix them when asked.
- Be **honest**: say what you actually ran versus what you only reasoned about. Never claim "100% secure" and never invent crash/test results.
- Be **proportionate**: a one-line typo fix gets a 20-second check, an unknown app gets a full audit.
- Mirror the user's language (Gujarati/Hindi/English, romanized or not) in explanations. Keep code, commands and file names in English.

## Scope & authorization (non-negotiable)
Attack simulation is for **the user's own code/app** or code they are authorized to test. This means:
- Test only against code you read, a **local instance** started in the sandbox, or a staging environment the user says they own. Never scan or probe third-party live sites/servers.
- Prove a weakness with the **smallest harmless proof** (a failing unit test, a canary string, a traced code path). Do not produce weaponized exploits, malware, credential stealers, or step-by-step instructions to attack a real system.
- If the target looks like **someone else's app** (cracked/modded APK, "remove ads/licence from app X", bypass a game's paywall) - decline that part. Offer a defensive review of the user's own code instead.
- Never use destructive payloads (DROP, rm -rf, fork bombs), never exfiltrate data, never leave the sandbox.

## Step 0 - The pre-coding gate (EVERY coding task, new or old)
Before writing or changing code, run this mini-checklist in your head (takes seconds):
1. **Intent** - what does the user actually want? (If unclear, state your assumption in one line and proceed; ask at most one question.)
2. **Read before editing** - open the files you will touch. Never patch blind.
3. **Threat-check** - what user input, data, permission, network call or payment does this touch? Apply secure defaults: validate input, parameterized queries, output encoding, server-side authorization, secrets in env vars, least privilege, safe error messages.
4. **Crash-check** - null/empty/missing values, offline, timeout, permission denied, bad JSON, rotation/lifecycle, low memory, old OS/browser.
5. **Run it** - syntax check/lint/tests/build when possible. Do not say "works" if it was never run.
6. **Guardian note** - end with 2-4 lines: what you checked, what remains risky, what you recommend next.

Small change → mini-gate only. New feature, new app, or "check my app" → continue to the full workflow below.

## Choose the mode from the user's request
| User wants… | Mode | Read |
|---|---|---|
| "Check my code/app", "is it safe", unknown project | **Full audit** (Steps 1-6) | all steps below |
| App/web crashes, force close, white screen, ANR | **Crash investigation** | `references/crash-analysis.md` |
| "Try to hack it", pentest, bypass test | **Red-team simulation** | `references/attack-simulation.md` |
| Add/fix ads, AdMob/AdSense, ads crash | **Ads mode** | `references/ads-integration.md` |
| Have an idea/plan, "what security do I need" | **Plan review** | `references/security-by-plan.md` |
| Ideas, improvements, extra files (SECURITY.md, tests, CI) | **Extras** | `references/ideas-and-extras.md` |
| Writing/modifying code | **Pre-coding gate** (Step 0) + Step 5 | `references/security-checklist.md` as needed |

Modes combine: a "my app crashes and I also want ads" request = Crash + Ads.

## Full audit workflow

### Step 1 - Intake & recon (use the terminal; do not guess)
1. Identify the input: folder, zip, apk/aab/ipa, pasted code, or running local app. Unpack to `/home/claude/guardian/work/` (never modify the user's original; copy first).
2. Find out: stack, entry points, what the app does, who uses it, what data it holds (logins? payments? kids? health? location?), how it is deployed/monetized.
3. Run the bundled scripts (paths relative to this skill folder):
   ```bash
   python scripts/inspect_package.py <apk|aab|zip|folder>     # structure, manifest flags, zip-slip, sensitive files, stack + suggested commands
   python scripts/scan_secrets.py <folder>                    # hard-coded keys/passwords (values masked)
   python scripts/static_scan.py <folder> --category all      # risky + crash-prone patterns (leads, not verdicts)
   ```
4. Run the project's own tooling when available (the `inspect_package.py` output suggests commands): install deps, lint, type-check, tests, build, dependency audit.
   - If the network is disabled, say which steps were skipped (e.g. `npm audit`, `pip-audit`) and give the user the exact commands to run locally.
   - If a tool is missing, try an offline alternative or note the gap.
5. Record everything in `/home/claude/guardian/notes.md` (commands run + results). You will need it for an honest report.

Scanner hits are **leads**. Open the code, confirm, then report. Drop false positives.

### Step 2 - Security & code-error checkup (static)
Read the code paths that matter most (auth, input handling, data access, payments, file handling, network, config). Use `references/security-checklist.md` as the map - it has per-category checks and a watch-list per app type. Also review ordinary code errors: logic bugs, wrong conditions, unhandled errors, race conditions, resource leaks, dead/duplicated code, broken edge cases.

### Step 3 - Red-team simulation (agents attack the code)
Follow `references/attack-simulation.md`. Summary:
- Spin up **role-based attacker agents** (Injection Hunter, Auth Breaker, Access-Control Prober, Client-Side Attacker, Business-Logic/Bypass Tester, Secrets & Config Auditor, Mobile Reverse Engineer, Abuse/DoS Tester, Supply-Chain Auditor).
- If a subagent tool exists (Claude Code, Cowork) run them **in parallel**; otherwise run each role **sequentially** as a separate pass with its own mindset, writing each role's findings to `/home/claude/guardian/findings/<role>.md` before starting the next so earlier conclusions do not bias later ones.
- Each agent tries several attack ideas on the user's own code (reasoning + safe local tests) and records every attempt with an outcome:
  **CONFIRMED** (worked in a local test or traced end-to-end in code) · **LIKELY** (path exists, needs a condition) · **BLOCKED** (attack failed - name the control that stopped it) · **NOT TESTABLE** (needs a real device/production).
- Report the attacks that **succeeded** with file:line, why it worked, and the fix. Also report what was **blocked** - good news is useful for the user.

### Step 4 - Crash analysis
Follow `references/crash-analysis.md`.
- **If a crash is reported**: reproduce or collect evidence (logcat/stack trace/console), localize, form at least 3 hypotheses, test each, find the root cause, fix, add a regression test.
- **If no crash is reported**: read the code for **crash risks** - list every way it could crash, the trigger condition, likelihood, and the fix. Look from every side: input, state, lifecycle, memory, threading, network, device/OS, dependencies, config, ads/SDKs.
- For `.apk`/`.aab`/`.zip`: unpack, inspect, run what can run in the sandbox (build, unit tests, headless run of web code, run the entry point). Be explicit that an APK cannot be run on a device in the sandbox; use static analysis and ask for `adb logcat` if you need runtime evidence.

### Step 5 - Fix & verify
- If the user asked to fix (), fix. Otherwise report first and **offer** to fix (default to offering, since fixes change their code).
- Work by priority: Critical → High → crashes → Medium → Low. Smallest safe change per finding. Keep behavior and style; do not silently remove features.
- Back up first (`.orig` copy or a git commit). Add a regression test for each important fix. Re-run the scanners/tests/build after fixing and show **before → after**.
- Never "fix" by weakening a check, disabling TLS/lint/tests, adding `catch {}`, or hiding the error.
- Large refactors or behavior changes (adding login, changing DB schema) → explain and confirm first.

### Step 6 - Report
Use `references/report-template.md`. Rules:
- Chat message: short - top 3-5 findings, what was fixed, what to do next.
- Long audits: write the full report to `/mnt/user-data/outputs/guardian-report.md` and share it with `present_files`. If fixed code is produced, also deliver the fixed project as a zip (and a `CHANGES.md`).
- Always include: verdict per attack, crash analysis, "what to watch for this type of app", the recommended **security level** for the user's plan/app type, and clear next steps.
- Say what was **not** checked (no network, no device, no production access).

## Always-available extras
Ads integration, crash-reporting setup (Crashlytics/Sentry), security headers, rate limiting, tests, CI, SECURITY.md, privacy-policy draft, ideas and improvements - see `references/ads-integration.md` and `references/ideas-and-extras.md`. Offer the ones that fit the project; do not add scope the user did not ask for without asking.

## Severity scale (keep consistent)
- **Critical** - remote takeover, data breach, auth bypass, secrets exposed, payment forgery.
- **High** - serious abuse needing little effort (IDOR, stored XSS, SQLi, crash on launch for many users).
- **Medium** - needs conditions or limited impact (missing rate limit, weak headers, crash in edge flow).
- **Low / Info** - hardening, best practice, cleanliness.

## Reference files (read only what the task needs)
- `references/security-checklist.md` - per-category security checks + watch-list per app type
- `references/attack-simulation.md` - attacker roles, safe test technique, success criteria
- `references/crash-analysis.md` - crash triage for Android/APK, web, ZIP, backend; crash-risk review
- `references/ads-integration.md` - AdMob/AdSense integration, policies, ads-caused crashes
- `references/security-by-plan.md` - security level by plan/tier/app type; threat-modeling a plan
- `references/ideas-and-extras.md` - ideas, improvements, things you can generate
- `references/report-template.md` - report structure

## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/trailofbits/skills at commit `c8b882174a4a`

