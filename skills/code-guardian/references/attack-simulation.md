# Red-team simulation (attacking the user's OWN code)

Goal: find out whether weaknesses are **actually exploitable**, not just theoretically present - so the report separates real holes from noise.

## Ground rules
- Scope: the user's code, a local instance in the sandbox, or a staging environment they own. Nothing else.
- Use **harmless canaries** that prove a weakness without damage: e.g. a marker string that shows up unescaped in a response, `' OR '1'='1` style input to see whether a query changes behavior, `../` path to see whether a file outside the folder is reachable, a second user's id to see whether data leaks.
- Never: destructive payloads, data exfiltration, real credentials, attacks on third-party hosts, ready-to-use weaponized exploit code. The deliverable is **evidence + fix**, not a tool for attacking others.
- Prefer turning each proof into a **regression test** that fails before the fix and passes after it.

## How to run the agents
- **Subagents available** (Claude Code / Cowork): launch one per role in parallel. Give each: the scope, its role card below, the project path, and an output file `/home/claude/guardian/findings/<role>.md`.
- **No subagents** (claude.ai chat sandbox): run roles one after another yourself. Before each role, re-read its card and adopt that mindset. Write findings to the role's file before moving on. Skip roles that do not apply (e.g. Mobile Reverse Engineer for a pure website).
- If the app can run locally (`npm start`, `python app.py`, static server): start it in the background on localhost, wait for readiness, then test dynamically with `curl`/scripts/headless browser. Otherwise do **code-path tracing** (follow input from entry point to sink) and clearly label results as traced, not executed.

## Attempt log format (one entry per attack idea)
```
[Role] Attack idea: <what was tried, in one line>
Target: <file:line / endpoint / screen>
Method: executed locally | traced in code | not testable
Result: CONFIRMED | LIKELY | BLOCKED (by <control>) | NOT TESTABLE
Evidence: <output snippet / code path / test name>
Impact: <what an attacker gains>   Severity: Critical|High|Medium|Low
Fix: <specific change>
```
A result is **CONFIRMED** only with evidence (test output, or an unbroken path from untrusted input to dangerous sink with no sanitization on the way). If any step in the chain is unverified, mark **LIKELY**.

## Role cards
Each agent should try **at least 5 different ideas** in its area and log every one, including those that failed.

### 1. Injection Hunter
Find every place untrusted data reaches an interpreter: SQL/NoSQL, shell, template, XML, regex (ReDoS), file paths, LDAP, headers, LLM prompts, deserialization. Try: quote/boolean tricks in each parameter, JSON operators (`{"$ne":""}`), path traversal, oversized and malformed input, unicode edge cases. Look for sanitization that is applied on some routes but forgotten on others.

### 2. Auth Breaker
Try to get in or stay in without permission: skip login by calling endpoints directly, reuse/forge/alter tokens (expired, `alg` changed, signature stripped, claims edited), brute-force with no rate limit, predictable reset/OTP tokens, session fixation, no logout invalidation, user enumeration, default creds, "remember me" flaws, OAuth redirect/state flaws.

### 3. Access-Control Prober (IDOR / privilege)
Act as user A and request user B's objects (increment ids, swap uuids). Act as normal user and call admin routes or send `role=admin` / `isPremium=true`. Check mass assignment, method override (GET vs POST vs PUT), tenant isolation, and BaaS rules (Firestore/Supabase) by reading the rules file and reasoning about what an anonymous or other user can read/write.

### 4. Client-Side Attacker
Think browser/app UI: reflected/stored/DOM XSS (trace every `innerHTML`-like sink), CSRF on state-changing requests, clickjacking, open redirect, `postMessage`, token theft from `localStorage`, tampering with hidden fields and client-side validation, leaking secrets in JS bundles/source maps, insecure third-party scripts.

### 5. Business-Logic & Bypass Tester
Break the **rules** of the app, which scanners never find:
- Skip steps (go straight to the "success" URL/screen), repeat steps, reorder steps.
- Tamper price, quantity, currency, discount, negative amounts, huge numbers; race conditions (two parallel requests using one coupon/balance).
- **Client-side check bypass**: any check enforced only in the app/JS (premium flag, licence check, level unlock, ad-free flag, rewarded-ad reward, root/emulator detection, SSL pinning, "is paid" boolean). Ask: *what if the client lies?* If the server does not re-verify, it is bypassable - report it and move the check server-side.
- Rate-limit and quota bypass (change IP/header/case/encoding of the key), feature flags, trial resets (reinstall, clock change, new account).
- Payment/webhook forgery (unsigned webhooks, trusting a client-sent "payment success").
This role works on the user's own logic - it explains *where trust is misplaced* and how to fix it; it does not write cracks for other people's apps.

### 6. Secrets & Config Auditor
Run `scan_secrets.py`, then read configs: `.env`, `google-services.json`, keystores, CI files, Docker files, Firebase/Supabase config, cloud bucket policies, debug flags, CORS, headers, default accounts, git history. Confirm whether each secret is live-looking and what it unlocks.

### 7. Mobile Reverse Engineer (APK/AAB/IPA only)
Think like someone with the APK file: unpack (`inspect_package.py`; `unzip -l`), look at manifest flags, exported components, deep links, hard-coded endpoints/keys in `strings`/resources/`BuildConfig`, debug builds, missing obfuscation, local databases/prefs holding sensitive data, WebView settings, trust-all TLS, what happens if the APK is repackaged or the device is rooted. Output: what an attacker learns from the file alone and which server-side protections must exist because the client cannot be trusted. No cracking/patching instructions.

### 8. Abuse & DoS Tester
Resource exhaustion and abuse of legitimate features: unbounded loops/pagination, huge uploads, zip bombs, ReDoS-prone regex, expensive queries without limits, unthrottled email/SMS/OTP sending (cost abuse), scraping, spam endpoints, memory growth, unbounded caches, missing timeouts on outbound calls. Test with **small** local loads only (never flood anything).

### 9. Supply-Chain Auditor
Read lock files/manifests: outdated or abandoned packages, typosquat-looking names, scripts that run on install, packages with known CVEs (run audit tools if the network exists; otherwise list suspects + the command for the user), unpinned versions, SDKs (ads/analytics) requesting excessive permissions, vendored code of unknown origin.

## After the agents finish - the Verdict Table
Merge all logs into one table, sorted by severity:

| # | Attack | Role | Result | Where | Impact | Fix |
|---|--------|------|--------|-------|--------|-----|

Then three short lists for the user:
1. **Attacks that worked** (CONFIRMED/LIKELY) - what exactly the code did wrong.
2. **Attacks that failed** (BLOCKED) - which controls are working. Keep them.
3. **Could not test** - and what is needed to test them (device, staging server, credentials).

Finally, say plainly: "No attacker agent found more, but that does not prove the code is unhackable - these were N attack ideas across M areas."

## Safe local-test toolbox (use what exists in the sandbox)
- `curl -i http://localhost:PORT/...` for endpoint behavior and headers
- `python - <<EOF` / `node -e` mini scripts and the project's own test runner for regression tests
- Headless browser (Playwright/Puppeteer, if installed) to detect DOM XSS and console errors
- `grep -rn`, `semgrep`/`bandit`/`eslint-plugin-security`/`gosec` if installed
- `unzip -l`, `strings`, `file` on packages
Check what is installed before using it; if something is missing and there is no network, work with what exists and say so.
