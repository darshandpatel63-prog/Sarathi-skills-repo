# Mobile-Only Developer Handoff (Phase 7 and 9)

The user writes and tests code from a phone. Desktop tools (Android Studio, Xcode, local emulators) are usually not available, so deliver a project that can be built in the cloud and set up with short copy-paste steps. Tools and pricing change - verify the current options by search before recommending one, and say if you could not verify.

## Contents
1. Delivery format
2. Recommended phone-friendly workflow
3. Step-by-step README rules
4. Environment variables from a phone
5. Folder structure
6. Troubleshooting section

## 1. Delivery format
- Deliver `BLUEPRINT.md` first, before code, so the user can review the whole plan on the phone.
- Provide the project as files (and a single zip) rather than long chat code blocks. Mention file paths clearly.
- Prefer many small files over a few huge ones - easier to open, edit and diff on a small screen.
- Keep each setup command copy-paste ready, one per line, with what it does in a few words.
- Include a short `README.md` first screen: what it is, 5-step quick start, where secrets go.

## 2. Recommended phone-friendly workflow
Options to evaluate (verify current availability):
- **Code editing**: a mobile code editor app, a Git client app, or GitHub's mobile web editor / Codespaces in a mobile browser for light edits.
- **Running the app**: Expo Go on the phone for fast preview (some native modules need a development build instead - say which features need one).
- **Building installable apps**: cloud build services (EAS Build) or GitHub Actions build the APK/AAB/IPA so no local Android Studio/Xcode is needed. iOS builds and TestFlight need an Apple Developer account.
- **Desktop and other platforms**: a CI matrix (Linux, Windows and macOS runners) builds installers/bundles per platform (`platform-matrix.md` section 7). A phone cannot run or test Windows/macOS/Linux builds - tell the user which platforms are "built, untested" and ask who can test them.
- **Backend hosting**: managed platforms with dashboards usable on mobile (Render, Railway, Fly.io, Supabase, Firebase, a VPS with a managed panel). Use the host's secret/environment-variable screen.
- **Source control**: GitHub with 2FA on; private repo; branch protection.
If something truly needs a computer (e.g. generating a signing keystore, initial native setup), say so up front and offer the cloud alternative (e.g. letting EAS manage credentials).

## 3. Step-by-step README rules
1. Numbered steps, each one action, each with the expected result ("you should see ...").
2. Split into: A) run the backend, B) run the app against it, C) deploy, D) build installable app, E) release.
3. State required accounts and free-tier limits honestly.
4. Mark every step that touches a secret with a lock icon note: "this value is SECRET - paste it only into <place>".
5. Provide a "verify it works" request/command for the backend and a smoke test for the app.

## 4. Environment variables from a phone
- Show exactly which screen/menu of the hosting provider holds environment variables, and list each variable: name - what it is - example fake value - public or secret.
- Local development: create `.env` from `.env.example`; for phone-only workflows prefer setting variables in the host dashboard and using a deployed dev backend.
- App build-time public values via the build tool's public-variable mechanism; secrets never.
- Explain how to rotate a key and redeploy.

## 5. Folder structure (default monorepo)
```
app-name/
├─ BLUEPRINT.md          # whole-project plan (frozen at Gate B, then a living change log)
├─ apps/
│  ├─ client/            # ONE shared codebase for the platforms the user chose
│  │  ├─ src|lib/{core,features,design,adapters,l10n}   # core = shared logic; adapters = per-platform (storage, permissions, files, updater)
│  │  ├─ android/ ios/ windows/ macos/ linux/            # only the chosen platforms
│  │  └─ app config      # reads only PUBLIC env values (+ eas.json or CI build config)
│  └─ api/               # NestJS/Express/Go/FastAPI backend
│     ├─ src/{modules,common,config,db}
│     ├─ migrations/
│     ├─ Dockerfile
│     └─ .env.example    # fake placeholders only
├─ packages/shared/      # types, API contract, validation schemas
├─ agents/               # BLACKBOARD.md, MESSAGES.md, DECISIONS.md
├─ docs/                 # STUDY_REPORT, DESIGN_DNA, DATA_MAP, PERMISSIONS, KEY_REGISTER (no values), RECOVERY_RUNBOOK,
│                        # DR_DRILL_LOG, ABUSE_PLAYBOOK, SECURITY_REGRESSION, SECURITY_BRIEFING, EXTRAS_ADDED, sbom/
├─ security/             # REGRESSION_MAP.json
├─ scripts/              # secret_scan.py, security_regression_map.py (copied from the skill)
├─ .github/workflows/    # CI: lint, test, secret scan, regression map, SBOM + scan, per-platform build + sign
├─ .gitignore
└─ README.md
```
Explain the reasoning for the layout in the README in a few lines.

## 6. Troubleshooting section
Add the 8-10 most likely problems with fixes: Metro cache errors, wrong API URL from a physical device (use the deployed URL or the machine's LAN address, not `localhost`), CORS/HTTPS confusion, expired tokens, push token not registering, build failing on a missing env var, store rejection reasons (permissions, missing deletion flow), keystore loss prevention.
