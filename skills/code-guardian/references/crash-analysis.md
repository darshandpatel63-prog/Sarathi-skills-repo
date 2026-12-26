# Crash analysis

Two situations, one rule: **evidence over guesses**.
- A) The user says it crashes → find out *why*, from every side, and fix the root cause.
- B) Nobody reports a crash → read the code and list *everything that could make it crash*.

## Contents
1. Triage ladder (crash reported)
2. Collect evidence by package type (APK, AAB, ZIP/source, web, backend)
3. Crash taxonomy - look from every side
4. Crash-risk review (no crash reported)
5. Fixing and preventing
6. How to talk about it (honesty rules)

---

## 1. Triage ladder (crash reported)
1. **Capture the facts**: what screen/action, how often (always/sometimes), which devices/OS/browser, since which version/change, crash on launch or later? Ask at most one question; first use whatever the user already gave (stack trace, screenshot, logcat, console error).
2. **Reproduce** if possible (run the code, run tests, headless browser, call the failing endpoint). Note exact command and output.
3. **Localize**: read the stack trace top-down to the first line of *the user's own code*; look at that function and its callers.
4. **Hypothesize**: write **at least 3** plausible causes, ranked. (E.g. null value / bad config / lifecycle / threading / missing permission / SDK init / low memory.)
5. **Test each hypothesis** (read code, add a log/assert, write a failing test, run it). Rule out with evidence, not vibes.
6. **Root cause**: state it in one sentence: "X happens when Y because Z."
7. **Fix** the cause (not just the symptom), then **prove it**: the reproduction no longer crashes and a regression test covers it.
8. **Check siblings**: grep for the same mistake elsewhere in the codebase.

## 2. Collect evidence by package type

### APK (`.apk`)
You cannot run an APK on a phone inside the sandbox. Do these instead and say so:
```bash
python scripts/inspect_package.py app.apk            # manifest flags, ABIs, dex, permissions, ads meta-data
unzip -l app.apk | head -50                          # structure
aapt2 dump badging app.apk                           # if aapt2 / apkanalyzer / androguard exist, prefer them
```
Static crash causes to check:
- **Missing `arm64-v8a`** native libs (crash/"app not installed" on 64-bit-only phones).
- **Manifest**: components with intent-filter but no `android:exported` (install fails on Android 12+); activity/service not declared; missing permission for an API used; wrong `targetSdk` behavior changes.
- **AdMob App ID missing** in manifest meta-data → crash at launch (see `ads-integration.md`).
- **R8/ProGuard**: `ClassNotFoundException`/`NoSuchMethodError` only in release - missing keep rules for reflection, Gson/Moshi models, JNI, WebView interfaces.
- **Multidex** disabled with minSdk < 21; huge assets/APK size; `OutOfMemoryError` with big bitmaps.
- **Min/max OS**: using APIs newer than minSdk without version checks.
If the user can get logs, ask for: `adb logcat -b crash` or `adb logcat *:E` right after the crash (look for `FATAL EXCEPTION`, `ANR in`, `Process ... has died`, `signal 11 (SIGSEGV)`).

Common logcat signatures → likely cause
| Signature | Usually means |
|---|---|
| `NullPointerException` / `kotlin.KotlinNullPointerException` | null from API/intent/view; `!!`; `lateinit` not initialized; fragment detached |
| `IllegalStateException: Fragment not attached` / `Can not perform this action after onSaveInstanceState` | UI action after lifecycle ended |
| `NetworkOnMainThreadException`, `ANR` | blocking work on main thread |
| `OutOfMemoryError` | large bitmaps, leaks, unbounded lists/caches |
| `ClassNotFoundException`, `NoSuchMethodError` (release only) | R8/ProGuard stripping |
| `UnsatisfiedLinkError` | missing ABI `.so` / wrong library name |
| `SecurityException: Permission Denial` | missing manifest permission or runtime grant |
| `ActivityNotFoundException` | component not declared / no app to handle intent |
| `BadTokenException`, `WindowLeaked` | dialog shown on dead activity |
| `RuntimeException: Unable to start activity ... Missing ... APPLICATION_ID` | AdMob/Firebase meta-data missing |
| `SQLiteException` / migration errors | schema changed without migration |

### AAB (`.aab`)
Manifest is protobuf: use `bundletool` (`bundletool dump manifest --bundle=app.aab`, `build-apks`) if available; otherwise unzip and inspect `base/` modules, `lib/` ABIs, and ask for the Play Console crash/ANR report ("Android vitals" → stack traces).

### ZIP / source project
```bash
python scripts/inspect_package.py project.zip        # stack + suggested commands
mkdir -p /home/claude/guardian/work && cd /home/claude/guardian/work && unzip -q /path/project.zip   # inspect first - never extract a suspicious zip blindly
```
Then follow the detected stack: install deps → build → run tests → start the app → exercise the crashing path. Note every error you see.

### Web / web app
- Start it locally, load pages in a headless browser (Playwright/Puppeteer if installed) and capture **console errors**, unhandled promise rejections, failed requests (4xx/5xx), hydration/render errors.
- White screen: usually an uncaught exception during render or a failed bundle load; look at the first console error.
- Check: undefined property access, `JSON.parse` on bad input, missing env variables in production build, wrong base path/routes, CORS, case-sensitive file names (works on Windows/Mac, breaks on Linux), service worker serving stale files, memory leaks (listeners/timers never cleared), infinite re-render loops.

### Backend / API
- Start it, hit the failing endpoint with `curl`, read the server log. Look for unhandled exceptions in async code (process exits on unhandled rejection), DB connection exhaustion, missing env/config, unbounded memory, timeouts, crash on malformed JSON.

## 3. Crash taxonomy - look from every side
Walk through all of these; for each, ask "can this happen here?"
1. **Input**: null/empty/very long/special characters/wrong type/malformed JSON/negative or huge numbers/unicode.
2. **State & lifecycle**: use-before-init, activity/fragment/component destroyed, rotation, background/foreground, process death and restore, double clicks, re-entrancy.
3. **Concurrency**: race conditions, main-thread blocking (ANR/freeze), shared mutable state, deadlocks, callbacks after teardown.
4. **Memory & resources**: leaks, large images/lists, unclosed files/cursors/sockets, unbounded caches, infinite loops/recursion (stack overflow).
5. **Network**: offline, slow, timeouts, partial responses, server schema change, redirects, TLS errors - each handled?
6. **Storage & permissions**: permission denied/revoked, disk full, file missing, DB migration, scoped storage rules.
7. **Device/OS/browser**: old OS, new OS behavior changes, different CPU (ABI), small screens, no Google Play Services, old browsers, Safari quirks.
8. **Configuration**: missing env/secrets/keys, wrong build variant, release-only (obfuscation/minification) issues, debug-only code in release.
9. **Dependencies & SDKs**: version conflicts, breaking upgrades, deprecated APIs, **ads/analytics/payment SDK init failures**, mediation adapter mismatches.
10. **Time & locale**: time zones, DST, date parsing, number formats, RTL, large clock skew.
11. **Error handling itself**: empty `catch`, swallowed errors that leave corrupt state, `fatalError`/`!!`/`unwrap()` on values that can be absent.
12. **Native/engine code** (games, C/C++): bad pointers, buffer overflows, GPU/driver differences, asset loading failures.

## 4. Crash-risk review (no crash reported)
Do this when the user says "check my app" or nothing crashes today.
1. Run `python scripts/static_scan.py <folder> --category crash` for leads.
2. List entry points (main/launch activity, routes, event handlers, background jobs). For each entry path, read the code asking: *"What input or condition would make this line throw?"*
3. Build a table:

| # | Where (file:line) | Could crash when… | Likelihood | Effect | Fix |
|---|---|---|---|---|---|

4. Group by theme (null handling, lifecycle, network, config, ads/SDK…) and give the top 3 to fix first - the ones on the launch path or used by most users.
5. Say clearly what you could not verify (e.g. real devices, production data).

## 5. Fixing and preventing
- Fix the cause: validate at the boundary, handle absence explicitly (`?.`/`firstOrNull`/`try-catch` **with** handling), move blocking work off the main thread, tie work to lifecycle (cancel on destroy), add keep rules, declare ABIs, add missing manifest entries.
- Add **regression tests** for every crash fixed.
- Add a **global safety net**: error boundary (React), `window.onerror` / `unhandledrejection` logging, `process.on('unhandledRejection')`, Android `Thread.setDefaultUncaughtExceptionHandler` that logs (not hides) - plus a crash reporter (Firebase Crashlytics, Sentry) so future crashes arrive with stack traces.
- Wrap third-party SDK initialization (ads, analytics) so an SDK failure cannot take the app down.

## 6. How to talk about it (honesty rules)
- State what you **reproduced** vs what you **inferred**. "I ran X and saw Y" vs "from the code, this can crash when…".
- If you could not run the app (APK, no device, missing secrets), say so and name the evidence that would settle it (logcat, console output, Play Console report).
- If the code looks crash-safe, say it - and give the remaining theoretical risks, not a made-up bug.
- Explain in the user's language, step by step: *what happens → why it crashes → what to change → how to confirm*.
