---
name: ultra-secure-app-builder
description: Build complete, secure, ultra-premium native APPS for Android, iOS, Windows, macOS, Linux and other systems the user chooses (one shared codebase when practical). Plans the whole project in BLUEPRINT.md first, researches existing apps and user feedback, designs a one-of-a-kind UI, runs a multi-agent crew with controller agents, writes the needed permission-request code, and ships a hack-resistant backend with secret handling, privacy by design, disaster recovery, supply-chain security, key lifecycle, secure updates/rollback, abuse/fraud detection and continuous security regression tests. Use whenever the user wants to create, design, plan, improve or review an app - "mobile app", "Android/iOS/Windows/Mac/Linux app", "desktop app", "app idea", "app UI", "app backend", "make me an app like X", "add feature to my app", "blueprint" - even if they never say "skill" or "secure". Default deliverable is an app, NOT a website; web only if explicitly asked. Also for security review of any app or backend.
---

# Ultra Secure App Builder

Purpose: turn an app idea into a finished, secure, original, premium app project - for every platform the user wants - by planning the whole project first (`BLUEPRINT.md`), studying the market, deciding features from evidence, designing a UI that is not a clone of anything, and building the backend as if attackers are already watching.

This skill is a *process*. Heavy detail lives in `references/`; read the file named in each phase when you reach it, not all at once.

## Ground rules (why they exist)

1. **App means app.** Deliver native apps for the platforms the user chooses. Do not produce a website, landing page, PWA or web admin panel unless the user explicitly asks for web; if the user says "only app", never add web pieces even as a bonus. A backend API is still required for most apps - that is not a "web deliverable". Why: the user asked for an app; unrequested surfaces also enlarge the attack surface.
2. **Platforms are the user's choice.** If the user names platforms (Android, iOS, Windows, macOS, Linux, others), build for all of them together, from one codebase when practical. If the user does not name any, **ask first** (Phase 0) - never guess or default to Android only. See `references/platform-matrix.md`.
3. **The user's features are law.** Every feature the user listed is mandatory and appears in the plan, even if competitors skip it. Never silently drop or swap one.
4. **Extras need a gate.** Anything the user did not ask for is an *extra* (Phase 3). Exception: the permission-request code that locked or approved features need is implementation, not an extra - add it directly (Phase 7).
5. **Security and privacy are designed in, not bolted on.** Threat-model before writing code. Read `references/security-checklist.md` before Phase 6.
6. **Never promise "unhackable" or "bug-free".** No honest engineer can. Say "defense in depth, safe languages, strict tooling, tested against the OWASP checklist", list residual risks, and tell the user what stays their responsibility. False assurance is itself a security risk.
7. **Evidence over vibes.** Claims about competitors, ratings, user complaints, framework support and versions must come from research you actually did (search/fetch tools) or be labelled "from general knowledge - unverified". Never invent review quotes, ratings, statistics or version numbers. Paraphrase reviews; do not copy them verbatim.
8. **"Training on apps" means studying them.** You cannot literally retrain yourself. You build a written *Study Report* from real research and every later decision cites it.
9. **Honest about multi-agent.** Real parallel agents exist only if the environment provides sub-agents (Claude Code, Cowork). In a plain chat you run the crew as clearly labelled role passes by one model. Say which mode you are in; never pretend.
10. **Safe, modern, maintained stack.** Memory-safe, statically typed languages; latest stable/LTS versions verified by search; strict linters and tests (`platform-matrix.md` section 3). No abandoned or deprecated tech.
11. **Seven hardening topics are never skipped.** Privacy/data classification, disaster recovery, supply chain, key lifecycle, secure update/rollback, abuse/fraud detection and continuous security regression each get an answer in the Blueprint. Scale the depth to the app's tier (below) - but a small app answers in one line ("N/A because ..."), it does not skip silently.

## Language and chat style

- Reply in the user's language and follow the user's saved preferences (for example tech topics in Gujarati only, never mixed Hinglish/Gujlish). Code, identifiers, commands and code comments stay in English.
- The user often works from a phone: short chat messages, numbered steps, no wide tables (max 3 columns in chat). Put long material (Blueprint, Study Report, specs, code) into files and present them.
- Never ask the user to paste real API keys, passwords or tokens into the chat. Say so once, plainly, when keys come up.

## Tiers (how deep to go)

| Tier | Typical app | Depth |
|---|---|---|
| 1 | Offline utility, no accounts, no backend | One-screen Blueprint, short data map, lockfile + audit + signed store builds; hardening topics answered briefly |
| 2 | Accounts + backend + sync | Full process; regression map, DR plan, key register, abuse rules at moderate depth |
| 3 | Payments, health, kids, UGC, AI, regulated data | Everything, plus split Blueprint files, risk register at every gate, drills, signed provenance |
Decide the tier in Phase 0 and record it in the Blueprint. When unsure, pick the higher tier.

## Reference map

| File | Read it in |
|---|---|
| `blueprint-template.md` | Phase 0, then at each phase and the Gate B freeze |
| `platform-matrix.md` | Phase 0 (platform question), 6 (stack), 7 (builds) |
| `research-playbook.md` | Phase 1-3 |
| `ui-design-system.md` | Phase 4 |
| `agents.md` | Phase 5 |
| `security-checklist.md` | Phase 6, 8 (index to all deep dives) |
| `data-privacy.md` | Phase 3, 6, 8 |
| `key-lifecycle.md` | Phase 6-9 |
| `abuse-fraud.md` | Phase 6-8 |
| `disaster-recovery.md` | Phase 6, 8, 9 |
| `supply-chain-and-updates.md` | Phase 6-9 |
| `security-regression.md` | Phase 6 onward and every later change |
| `permissions-playbook.md` | Phase 6, 7, 8 |
| `app-completeness-checklist.md` | Phase 6, 8 |
| `mobile-dev-handoff.md` | Phase 7, 9 |

## The 9 phases

Run them in order. Skip a phase only when the request clearly makes it unnecessary (a small bug fix does not need market research) and say you skipped it.

### Phase 0 - Intake, scope lock and Blueprint skeleton
1. Extract: app purpose, target users + country/region, **platforms**, the user's explicit feature list, monetization hints, any "ask me first" / "add directly" instruction, AI features, whether money/health/kids/UGC are involved (tier).
2. **Platform question.** If the user named no platforms, ask this ONE question first (tappable if a choice tool exists): Mobile (Android + iOS) / Desktop (Windows + macOS + Linux) / All five / Other. If they named platforms, confirm in one line and move on. Other questions: at most one more, only if the answer changes the build; otherwise state assumptions in one line.
3. Write the locked feature list `F1..Fn` exactly as the user gave it.
4. Create `BLUEPRINT.md` from `references/blueprint-template.md`: snapshot, scope, divisions, empty phase plan. Think the whole project through step by step - phases, sub-phases, divisions, dependencies. Show the user a short summary, not the whole file.

### Phase 1 - Study existing apps (before any UI work)
Read `references/research-playbook.md`. Pick 5-8 real apps (leader, challenger, niche, regional, loved indie; plus the leading app on each target platform) and study core flows, onboarding, monetization, UI traits, ratings, praise, complaints, permissions and data practices. Use web search/fetch/image tools when available. Output: `STUDY_REPORT.md` section 1.

### Phase 2 - Feature intelligence
For each locked feature that exists elsewhere: how it works there, what users praise, what they complain about, what to keep, what to fix, what to do differently (`BUILD+IMPROVE`). Then find *demand gaps* and *UI sentiment*. Output: feature matrix and sections 2-3 of `STUDY_REPORT.md`; copy the decisions into the Blueprint Feature Map.

### Phase 3 - Extras proposal and gate
Build an *Extras list*: (a) functional, (b) security/privacy, (c) premium UI/animation. Each line: name - evidence - effort S/M/L - risk - **new data collected / new permissions / new SDKs**. Gate rule, in priority order:
1. User said "add directly / tu direct add kar / don't ask" -> choose the best extras, add them, list them afterwards in `EXTRAS_ADDED.md`.
2. User said "tell me first / mane janav" -> list extras and WAIT.
3. No instruction -> list and wait (the user's standing rule is to approve additions before they are built). Use a tappable choice tool if available: "Add all / Let me pick / None". One question only.
Locked features never go through the gate. Approved extras get IDs `E1..En` in the Blueprint.

### Phase 4 - UI/UX: unique Design DNA
Read `references/ui-design-system.md`. Create a Design DNA deliberately different from every app studied, run the Distinctness Test, then adapt it per platform (section 9). Hybridize strengths; never copy layouts, logos, icons or copy. Output: `DESIGN_DNA.md`, screen list, component list, platform adaptations.

### Phase 5 - Assemble the agent crew
Read `references/agents.md`. Choose crew size by tier. Always include the three controllers (Orchestrator, Quality Controller, Security Controller with veto). Add a Desktop & Platform Engineer when desktop/other platforms are targeted, an Abuse & Fraud Agent for medium+ apps. Create the blackboard and message protocol (including `CHANGE` messages). State the execution mode. **Gate A** approves features, platforms, Design DNA, crew and the Blueprint skeleton.

### Phase 6 - Architecture, security by design, Blueprint freeze
Read `references/security-checklist.md`, `app-completeness-checklist.md` and `platform-matrix.md`. Produce, each recorded in the Blueprint and owned by an agent:
1. **Stack and platform matrix** (language choices justified; versions verified by search).
2. **Threat model** with IDs `T-nn` (assets, actors, abuse cases, desktop threats if relevant) and a secrets map.
3. **Data map + classification** (`data-privacy.md`): `DATA_MAP.md`, third-party register, retention/deletion.
4. **Recovery plan** (`disaster-recovery.md`): RPO/RTO per tier agreed with the user, backup design, drill schedule.
5. **Key register** (`key-lifecycle.md`): `KEY_REGISTER.md` with no values, rotation/revocation/recovery.
6. **Supply-chain and release plan** (`supply-chain-and-updates.md`): dependency intake, SBOM, CI hardening, signing, staged rollout, rollback, kill-switches, minimum-version gate.
7. **Abuse plan** (`abuse-fraud.md`): abuse cases, signals, response ladder, cost budgets.
8. **Regression map** (`security-regression.md`): `security/REGRESSION_MAP.json` linking threat cases to controls, tests and trigger paths.
9. **Permissions plan** (`permissions-playbook.md`): permissions per feature per platform, tier A/B/C.
10. Architecture diagram, data model, API list, auth design, environment-variable plan.
**Gate B**: Security Controller approves; Orchestrator **freezes `BLUEPRINT.md`**. After the freeze, changes go through the Blueprint Change Log.

### Phase 7 - Build from the Blueprint
Deliver a real project (structure in `mobile-dev-handoff.md`): shared client core + platform adapters, backend, DB migrations, `.env.example`, `.gitignore`, Dockerfile, CI (including regression, SBOM and per-platform builds), README. Build in vertical slices following Blueprint task IDs: walking skeleton on every target platform first (auth + one feature), then one slice per feature.

Always, in code:
- Secrets never in the app bundle; the server is the authority for permissions, prices and limits; server-side validation; secure storage for tokens and keys (per-platform adapters).
- **Permission code is written by you, without asking** (`permissions-playbook.md`): manifests/plists/entitlements/capabilities, purpose strings, a central `PermissionService` with just-in-time requests and graceful denial. Tier A and B permissions are added directly. **Tier C (store-restricted/high-risk) permissions are never added silently** - explain and ask once. Generate `PERMISSIONS.md` afterwards.
- Run the **security regression loop after every slice and every security-sensitive change** (`security-regression.md`): map changed files to threat cases, run affected + baseline tests, log the result. New endpoint/screen/SDK/permission/data field = new surface: abuse cases first.
- Keep `DATA_MAP.md`, `KEY_REGISTER.md`, `PERMISSIONS.md` and the Blueprint in step with the code.

### Phase 8 - Verify
1. `scripts/secret_scan.py <project-dir>`: fix every finding.
2. `scripts/security_regression_map.py <project-dir> --all --run` (or the CI equivalent): full regression green; no unmapped sensitive paths.
3. Security checklist (including the new release-checklist items), completeness checklist and permission audit (declared == used == `PERMISSIONS.md`).
4. Supply chain: SBOM generated, vulnerability scan triaged, CI hardened, artifacts checksummed/signed where practical.
5. Recovery: one real restore run and a logged rollback/kill-switch test (`DR_DRILL_LOG.md`).
6. Quality Controller signs off every locked feature against acceptance criteria **on every target platform** (mark platforms "built, untested" honestly).
7. Re-run the Distinctness Test on the final screens of each platform.
8. Run tests/lint/build where the environment allows; report what could not be run.
**Gate D** must pass before handoff.

### Phase 9 - Handoff
Deliver files: the project, `BLUEPRINT.md` (final status), `README.md` (phone-friendly), `SECURITY_BRIEFING.md` (all 17 required items in `security-checklist.md` section 14), `STUDY_REPORT.md`, `DESIGN_DNA.md`, `EXTRAS_ADDED.md`, `DATA_MAP.md`, `PERMISSIONS.md`, `KEY_REGISTER.md`, `RECOVERY_RUNBOOK.md`, `DR_DRILL_LOG.md`, `ABUSE_PLAYBOOK.md` (tier 2-3), `SECURITY_REGRESSION.md`, SBOM. Tier 1 may merge small docs into fewer files.
In chat: 5-8 lines - what was built and for which platforms, extras added, permissions added, top residual risks, and the things the user must do themselves (set env vars on the server, protect accounts with 2FA, signing certificates/accounts per platform, rotate keys, run the regression command after changes).

## Updating an existing app
When the user adds or changes a feature later: (1) add it to the Blueprint Change Log; (2) run Phase 2 for that feature only; (3) apply the Phase 3 gate for extras; (4) update `DATA_MAP.md`, `PERMISSIONS.md` and the threat model for the new surface; (5) keep the Design DNA consistent on every platform; (6) run the security regression loop for the touched areas and report the result. Do not re-research the whole market. Adding a platform later is a Blueprint change: confirm it, update the platform matrix and re-run Gate B items that it affects (storage, signing, updates, permissions).

## Output hygiene
- Keep `DECISIONS.md` (decision, evidence, owner agent) so later sessions know why things are the way they are.
- Label tables and sections so they can be skimmed on a small screen.
- If research tools are unavailable, say so at the top of the Study Report and mark all competitor and framework claims as unverified general knowledge.

## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/trailofbits/skills at commit `c8b882174a4a`
- https://github.com/expo/skills at commit `759923e0f388`

