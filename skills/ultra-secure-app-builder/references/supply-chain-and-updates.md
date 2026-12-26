# Software Supply Chain and Secure Updates (Phases 6, 7, 8, 9)

Part A protects what goes *into* the app and how it is built. Part B protects what goes *out* to users and how to pull it back. Tool names and features change - verify the current tooling by search and say if you could not.

## Contents
Part A - Supply chain
1. Threats
2. Dependency intake rules
3. Integrity and provenance
4. SBOM and vulnerability handling
5. CI/CD hardening
6. Artifact verification and signed releases
Part B - Secure update and rollback
7. Update channels and threats
8. Integrity rules for updates
9. Staged rollout
10. Emergency rollback and kill-switch
11. If an update channel or key is compromised
12. Scaling and checklist

## Part A - Supply chain

### 1. Threats to plan for
Malicious or typosquatted packages; dependency confusion (a public package shadowing a private name); a maintainer account takeover; a compromised build tool or GitHub Action; secrets stolen from CI logs/caches; tampered build output; a stolen signing key; a malicious or data-hungry SDK; a vulnerable base image; a poisoned update server.

### 2. Dependency intake rules
Every new dependency (and every new SDK) is a decision, announced to the Security Controller (existing rule) and recorded in `DECISIONS.md`:
- Do we need it? Could 20 lines of our own code or the platform API do the job?
- Healthy: recent releases, multiple maintainers, real usage, readable source, licence compatible, no known unpatched critical issues, no suspicious install scripts, name checked for typosquatting.
- Smallest scope: prefer packages with few transitive dependencies; avoid dependencies for trivial functions.
- Private package names are reserved/scoped; configure registries so internal names cannot resolve publicly.
- Third-party SDKs also pass `data-privacy.md` section 5.
- Remove unused dependencies at Phase 8.

### 3. Integrity and provenance
- Commit lockfiles; install reproducibly from them (`npm ci`, `pip` with hashes, Gradle dependency verification, `go.sum`, `Cargo.lock`, Dart/Flutter `pubspec.lock`, Swift package pins). Fail the build if a lockfile and manifest disagree.
- Verify registry signatures/provenance where the ecosystem supports it (for example `npm audit signatures`).
- Pin tool and container versions; prefer container images by digest, not by moving tag; use minimal, regularly rebuilt base images.
- Do not run unreviewed install/postinstall scripts from new packages (`--ignore-scripts` as a default for audits, then allow explicitly).
- Mirror or vendor critical dependencies when the risk justifies it.

### 4. SBOM and vulnerability handling
- Generate an **SBOM** (CycloneDX or SPDX) for every release build with a maintained tool (e.g. Syft, or the ecosystem's CycloneDX generator) covering the app, backend and container images. Store it with the release artifacts and keep it per version.
- Scan the SBOM/lockfiles with a vulnerability scanner (e.g. OSV-Scanner, Grype or Trivy) in CI on every change and on a nightly schedule - new CVEs appear after you ship.
- Triage rule: is the vulnerable code reachable in our app? Record "affected / not affected / fixed" with a reason (VEX-style note). Suggested starting targets, to confirm with the user: critical or actively exploited - patch or mitigate within days; high - within weeks; others - next release.
- Keep a short list of "pinned for a reason" dependencies with an owner and a review date.
- Enable automated update PRs (Dependabot/Renovate) with required tests; never auto-merge major security-sensitive upgrades unreviewed.

### 5. CI/CD hardening
- **Least privilege tokens**: default CI token read-only; grant write per job only when needed.
- **Pin third-party actions/plugins to a full commit SHA** and review them; prefer first-party or widely audited ones.
- **No secrets in pull-request builds from forks**; be careful with workflows that run untrusted code with secrets (e.g. `pull_request_target`).
- **Short-lived credentials**: use OIDC federation to cloud/stores instead of long-lived keys stored in CI.
- **Protect branches and environments**: required reviews, required status checks (including the security regression suite), environment protection and manual approval for production deploys and signing jobs.
- **Separate build, sign and deploy** jobs; the signing job runs only on protected branches/tags and has no access to PR code.
- Ephemeral runners; no self-hosted runners on public repos; clean caches for release builds (cache poisoning).
- Secret scanning with push protection on the repository; log masking; never `echo` secrets; audit logs reviewed.
- Reproducible builds where practical (same input -> same output) so an independent rebuild can detect tampering.
- Protect the maintainer accounts: 2FA/passkeys on the code host, package registries, cloud, stores.

### 6. Artifact verification and signed releases
- Produce per-release **checksums** and, where practical, **signed provenance/attestations** (e.g. SLSA-style provenance, GitHub artifact attestations, Sigstore/cosign signatures) linking each artifact to its source commit and build.
- Platform signing is mandatory and separate from provenance: Play App Signing, Apple signing and notarization, Windows signing, Linux repository/Flatpak signing (see `platform-matrix.md`). Signing keys live in an HSM/KMS/managed signing service (`key-lifecycle.md`), never as files in the repo or CI variables when avoidable.
- **Verify before you deploy or publish**: the deploy job checks the artifact digest/signature produced by the build job; production pulls images by digest; the update client verifies signatures (Part B).
- Publish checksums and a short "how to verify" note for directly distributed desktop builds.
- "Where practical": Tier 1 apps get lockfile + audit + checksums; Tier 3 apps get the full set.

## Part B - Secure update and rollback

### 7. Update channels and threats
Channels: store updates (all platforms); over-the-air JS/asset updates (for example Expo EAS Update); desktop self-updaters for directly distributed apps; backend deploys; remote configuration/feature flags.
Threats: a compromised update server or CDN; man-in-the-middle; **downgrade/rollback attacks** (pushing an older vulnerable version); a malicious or mistaken pipeline push; an unsigned or wrongly signed bundle; a bad update that crashes everyone; an update that quietly widens permissions or data collection.

### 8. Integrity rules for updates
1. **Sign every update; the client verifies before applying.** The public key is embedded in the shipped app (not fetched from the same server that serves updates).
2. Transport over TLS; never accept plain HTTP.
3. **Monotonic versions**: the client refuses to install a version lower than the current one unless a correctly signed, explicit rollback instruction says so. Manifests carry version, hash, minimum compatible version and expiry.
4. The update-signing key is separate from the CI deploy credentials and from store keys; it is stored offline/HSM or a managed signing service; rotation and revocation are documented (`key-lifecycle.md`).
5. OTA channels only ship what store policy allows (typically JS/assets, not new native code or new permissions). Any change to permissions, entitlements, data collection or native code goes through a store release **and** updates `PERMISSIONS.md`, `DATA_MAP.md` and triggers the regression suite.
6. Direct-distribution desktop updaters verify signature and version before replacing files, apply atomically with the ability to restore the previous version, and do not need admin rights for routine updates.
7. Backend deploys: artifacts verified by digest; database migrations are backwards compatible (expand, then contract) so a rollback is possible.
8. Updates never silently weaken security settings (pinning, storage, permissions).

### 9. Staged rollout
- Path: internal build -> closed beta (TestFlight / Play testing tracks / opt-in channel) -> small percentage (about 1-5%) -> larger steps -> 100%, with a minimum observation time per step.
- **Automatic halt criteria** defined in advance: crash-free sessions drop, error/latency rise, auth or payment failures rise, abuse signals spike, key business events drop. Name the dashboard and the person who can stop the rollout.
- Use store staged/phased rollout features on mobile; percentage rollout and channels for OTA and desktop updaters.
- Ship risky features **dark** behind a flag; enable by cohort after the code is already out.
- Keep each release small and reversible; avoid bundling a schema migration and a major feature in one step.

### 10. Emergency rollback and kill-switch
- **Remote kill-switches** (server-controlled flags) for each risky capability: payments, uploads, AI features, a login method, a third-party integration, a whole feature. The app reads them at startup and periodically.
  - Authenticated and integrity-protected (signed config or a trusted authenticated endpoint); changes are audit-logged and need two-person approval in production when feasible.
  - **Fail safe**: if the flag service is unreachable use the last known good value; security-relevant features never fail open.
  - Test them before launch (flip in staging, verify UI behaviour and server-side enforcement - the server must also refuse the disabled action).
- **Minimum supported version gate**: the backend can reject versions below a floor and the app shows a friendly "please update" screen with a store link.
- **Rollback options by channel**:
  - Backend: blue/green or canary deploy; keep the previous artifact ready; one-command rollback.
  - OTA: republish the last good signed bundle (higher version number if the client is monotonic) or roll back to the embedded bundle.
  - Store apps: halt the staged rollout, enable kill-switches, ship a hotfix with an expedited review request (you cannot un-install users' updates).
  - Desktop self-updater: publish a fixed higher version; for severe cases a signed instruction that tells clients to hold or pin.
- Practice the rollback in staging at least once before launch and log it (`DR_DRILL_LOG.md`).

### 11. If an update channel or key is compromised
Contain (stop publishing, disable the channel/kill-switch the feature), revoke and replace the signing key via a trusted path (previous-key-signed rotation or a store release with a new embedded key), invalidate affected versions server-side, force-update through the minimum-version gate, rotate related credentials, inspect logs and artifacts for tampering, notify users and stores as required, write the post-incident review, and add regression tests (`security-regression.md`). Procedure lives in `RECOVERY_RUNBOOK.md`.

### 12. Scaling and checklist
- Tier 1: lockfile, audit, checksums, store signing, store phased rollout, a remote minimum-version gate if there is a backend.
- Tier 2: add SBOM + scanning, CI hardening, kill-switches, staged rollout with halt criteria.
- Tier 3: add signed provenance, signed OTA/updater with key custody, two-person production approvals, rollback drills.
Checklist:
- [ ] Lockfiles committed; installs reproducible; registry signature/provenance checks on where supported
- [ ] SBOM generated per release; vulnerability scan in CI + nightly; triage notes recorded
- [ ] CI: least-privilege tokens, SHA-pinned actions, no secrets for forks, OIDC, protected branches/environments
- [ ] Release artifacts checksummed and signed/attested where practical; deploy verifies them
- [ ] Update client verifies signatures and rejects downgrades; keys custody documented
- [ ] Staged rollout with automatic halt criteria defined
- [ ] Kill-switches and minimum-version gate implemented, server-enforced, tested, fail-safe
- [ ] Rollback rehearsed; compromise response written
