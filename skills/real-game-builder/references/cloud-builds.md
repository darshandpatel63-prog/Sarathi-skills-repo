# Building Installable Artifacts Without a Local Toolchain

Use when the current environment cannot produce the target build, or the user works only from a phone. Goal: push code to a repo, CI builds the artifact, user downloads it. Verify current action names/versions and engine docs by web search before writing workflows; the snippets below are starting points, not guaranteed-current.

## General pattern
1. Repo with the engine project and a CI workflow (GitHub Actions or equivalent).
2. Secrets (keystore, passwords, license keys, API keys) live only in CI secrets, never in the repo, logs, or chat.
3. Debug build first to confirm the pipeline; then a signed release build.
4. Upload the artifact (APK/AAB/installer) as a CI artifact or release asset; give the user the tap path to download it.
5. A debug or unsigned build is labeled DEBUG and is never called a release (rule 24).

## Per engine
- Godot: install matching export templates, configure the Android export preset (SDK, keystore via env/secrets), then export headless: `godot --headless --export-release "Android" build/game.aab` (use `--export-debug` for debug). Commit `export_presets.cfg` without credentials.
- Unity: use a maintained community build action (such as game-ci) with the Unity license provided as a secret; build target Android/Windows/macOS/Linux; iOS needs a macOS runner and Apple signing assets.
- Unreal: very large builds; usually needs a self-hosted runner or build service; plan disk and time.
- Native Android (Kotlin/Java/C++): Gradle `assembleRelease` / `bundleRelease` with signing config read from env.
- iOS (any engine): macOS runner, Xcode archive, provisioning profile and certificate from secrets; cannot be produced on Linux.

## Minimal Android keystore handling
- Generate the keystore once, store base64 in a CI secret, decode at build time, delete after build.
- Back up the keystore securely; losing it can block store updates (consider Play App Signing).

## Phone-friendly instructions
Keep steps to taps: open repo, run workflow, wait, open Actions run, download artifact, install (allow install from this source for sideloading). Provide one short numbered list, no desktop-only steps.

## Evidence to record
CI run link/ID, artifact name and size, signing status (debug/release), engine version, and whether the artifact was installed and launched on a real device (if not, mark UNVERIFIED).
