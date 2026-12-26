# Security Checklist (Phases 6 and 8)

Read before designing the backend. Goal: defense in depth. No app is "100% hack-proof" - never claim it. Reduce the chance of compromise, limit the damage if it happens, and detect it quickly.

## Contents
1. Golden rules
2. Secrets and environment variables
3. Authentication and sessions
4. Authorization
5. API and backend hardening
6. Database and data protection
7. Mobile app hardening (OWASP MASVS)
8. Payments
9. AI features
10. Dependencies and supply chain
11. Infrastructure and operations
12. Threat-model quick method (STRIDE)
13. Release checklist
14. SECURITY_BRIEFING.md - what to tell the user
15. Deep-dive references (privacy, recovery, supply chain, keys, updates, abuse, regression)

## 1. Golden rules
1. **The app is hostile territory.** Anyone can unpack an APK/IPA, read its strings, intercept traffic and modify the app. Assume the client is fully compromised.
2. **Nothing secret ships in the app.** Not API keys, DB passwords, signing secrets, admin tokens, or third-party private keys. If the app can read it, so can an attacker.
3. **The server decides.** Permissions, prices, discounts, limits, subscription status and ownership are checked on the server for every request.
4. **Least privilege everywhere**: DB users, API keys, cloud roles, app permissions.
5. **Deny by default.** New endpoints/tables are private until explicitly opened.
6. **Collect less data.** Data you never store cannot leak.
7. **Fail safely and quietly**: generic errors to users, details only in protected logs.

## 2. Secrets and environment variables
**Classify every value** in a secrets map (`SECRETS_MAP.md`):
| Value | Secret? | Lives where |
|---|---|---|
| DB password, JWT signing key, payment secret key, LLM key, SMTP/SMS key, webhook secrets, service-account JSON | **Secret** | Server env / secret manager only |
| Supabase anon key, Firebase client config, Maps key | Public by design - **but only safe with RLS / security rules / key restrictions** | App OK; restrict by package name + SHA-256 / bundle ID, enable RLS/rules |
| Supabase service-role key | **Secret - never in app** | Server only |

Practices:
- Backend reads secrets from environment variables (`process.env`) loaded by the host; validate them at startup with a schema (fail fast if missing).
- Commit `.env.example` with fake placeholders; `.gitignore` must list `.env`, `.env.*` (except example), `*.pem`, `*.p12`, `*.jks`, `*.keystore`, `google-services.json` (if it contains server secrets), service-account files.
- **Expo/React Native trap**: any variable prefixed `EXPO_PUBLIC_` (and similar `NEXT_PUBLIC_`, `VITE_`) is bundled into the app and public. Never put a secret behind such a prefix.
- Production: use the host's secret manager (Render/Railway/Fly secrets, AWS Secrets Manager/SSM, GCP Secret Manager, Doppler, Vercel env) - not files on disk. CI secrets via the CI vault; EAS secrets for build-time values.
- Separate dev / staging / prod environments with different keys. Use test-mode keys while developing.
- Add secret scanning: pre-commit hook (gitleaks/trufflehog) and CI step; run `scripts/secret_scan.py` before every handoff.
- Generation, storage, separation, rotation, revocation, expiry and recovery of every key follow the full lifecycle in `key-lifecycle.md` (a `KEY_REGISTER.md` with no values). If a secret ever reaches git, a chat, a screenshot or a log: **treat it as leaked and rotate immediately** - deleting the commit is not enough.
- Never log secrets, tokens, OTPs or full request bodies with credentials.

## 3. Authentication and sessions
- Prefer a proven provider/library (OIDC/OAuth 2.1, Supabase Auth, Firebase Auth, Auth0, Clerk) over hand-rolled auth. If custom: follow below.
- Passwords: argon2id (or bcrypt cost >= 12), length-based policy, check against breached-password lists, no composition tricks.
- Tokens: short-lived access token (about 15 min) + rotating refresh token with reuse detection and server-side revocation. Store in **Keychain/Keystore via secure storage** (e.g. `expo-secure-store`), never AsyncStorage/plain files/logs.
- JWT: pin the algorithm, verify `iss`, `aud`, `exp`; asymmetric keys if multiple services; never accept `alg: none`.
- OTP/phone login: hash OTPs, 5-10 min expiry, attempt limits per number and per device/IP, resend cooldown, protect against SMS-pumping fraud (cost abuse) with per-number and global caps.
- Rate limit and lock out login/reset endpoints; return identical responses for existing and non-existing accounts (no user enumeration).
- Password reset: single-use, short-lived, hashed token; invalidate all sessions after reset.
- Offer MFA for sensitive apps. Biometrics unlock a *local* secret; they do not replace server authentication.
- Logout and "log out all devices" must revoke refresh tokens server-side.

## 4. Authorization
- Check ownership on **every object access** (prevents IDOR/BOLA, the most common API flaw): `WHERE id = :id AND owner_id = :current_user`.
- Role checks in a central layer (guards/middleware/policies), not scattered in handlers.
- Protect against mass assignment: whitelist writable fields; never bind the raw request body to a DB model.
- Use unguessable IDs (UUIDv4/ULID) but do not rely on that as the only control.
- If using Supabase/Postgres RLS: enable RLS on every table, write explicit policies, test them with two different users.
- Admin actions: separate admin roles, audit-logged, ideally behind extra authentication.

## 5. API and backend hardening
- HTTPS only; HSTS; TLS 1.2+.
- Validate every input on the server with a schema (zod, class-validator, pydantic): type, length, range, format, allowed values. Reject unknown fields.
- SQL: parameterized queries/ORM only; no string-built SQL. NoSQL: reject operator injection (`$ne`, `$gt`) in user input.
- Output encoding; never render user HTML in WebViews without sanitising.
- Rate limiting per IP **and** per user/token, stricter on auth, search, uploads, AI and SMS/email endpoints. Add request body size limits and pagination caps. Rate limits are the floor: detection, risk scoring and responses to bots, scraping, account, cost and payment abuse are in `abuse-fraud.md`.
- Security headers (helmet or equivalent), strict CORS allow-list (native apps are not subject to CORS - do not use `*` to "make it work"), disable stack traces and verbose errors in production.
- File uploads: check type by content, cap size, rename files, store outside the web root/in object storage, scan if risk warrants, serve via signed URLs, strip metadata (EXIF location) from images.
- SSRF: never fetch user-supplied URLs from the server without allow-list and blocking internal IP ranges.
- Webhooks: verify signatures, check timestamps, make handlers idempotent.
- Idempotency keys for payments and other money-like actions.
- Background jobs and queues: authenticate, no secrets in payloads.
- Structured logging with request IDs; redact PII/tokens; alerting on spikes in 401/403/429/5xx.
- Error responses: consistent shape, no internals.

## 6. Database and data protection
- Database not reachable from the public internet (private network/allow-list); strong unique credentials; separate least-privilege roles for app vs migrations.
- Encryption at rest (managed DB default) and in transit. Extra field-level encryption for highly sensitive data (health, ID numbers) with keys in a KMS.
- Data minimisation and retention: define how long each data type is kept; delete on schedule. Data classification (C0-C4), the data map, third-party sharing and deletion rules are in `data-privacy.md`.
- Automated, encrypted, tested backups; document restore steps. RPO/RTO, delete-protected copies, restore drills and the recovery runbook are in `disaster-recovery.md`.
- **Account deletion**: in-app path that really deletes or anonymises user data (required by Google Play and Apple App Store policies - check current wording).
- Soft-delete only if there is a legal reason; otherwise delete.
- Do not store card numbers or CVV; use the payment provider's hosted fields/SDK.
- Privacy: collect consent for analytics/tracking, respect OS tracking permissions, provide data export where laws require. Check applicable laws for the target market (e.g. India DPDP Act, GDPR, children's privacy rules); see `data-privacy.md` sections 7 and 9.

## 7. Mobile app hardening (OWASP MASVS-aligned)
Desktop and other platforms: also apply `platform-matrix.md` (per-platform storage and signing, section 9 desktop threats).
- Secure storage for tokens and sensitive values (Keychain/Keystore). Nothing sensitive in AsyncStorage, SQLite plain text, logs, or clipboard.
- Android: `allowBackup="false"` (or tight backup rules), `usesCleartextTraffic="false"`, `debuggable=false` in release, minimal permissions, exported components only when needed, enable R8/ProGuard shrinking; Hermes bytecode helps but is not protection for secrets.
- iOS: App Transport Security on, no arbitrary loads, Keychain accessibility classes (`WhenUnlockedThisDeviceOnly` for sensitive items).
- Certificate pinning for the app-to-backend channel **with a rotation plan** (pin backup keys) - a bad pinning rollout can lock everyone out.
- Root/jailbreak/emulator/debugger detection and Play Integrity / App Attest / DeviceCheck as *signals* for risky actions (payments, rewards, high-value accounts). These raise cost for attackers; they are not unbreakable - decisions still happen server-side.
- Screens with sensitive data: block screenshots/recents preview (`FLAG_SECURE`, blur on background); clear sensitive text from clipboard.
- Deep links / universal links / intents: validate every parameter; never trigger privileged actions from a link without re-auth; verify app links (assetlinks.json / apple-app-site-association).
- WebView: disable JS bridges unless needed, allow-list origins, no `file://` access, no remote debug in release.
- Code signing keys: back up the upload/signing keystore safely (loss is unrecoverable); use Play App Signing; never commit keystores.
- OTA updates (Expo EAS Update, CodePush): sign updates, restrict who can publish; client-side signature verification, downgrade protection, staged rollout and kill-switches are in `supply-chain-and-updates.md` Part B.
- Tamper/abuse: sign critical API requests only as a speed bump; real defence = server validation and rate limits.
- Obfuscation raises the effort to reverse-engineer but never protects secrets.
- Untrusted files the app opens or extracts (archives, images, documents): block path traversal ("zip-slip") and symlink escapes, cap size, entry count and decompression ratio, parse with memory-safe libraries, fuzz the parsers, and write to a private temp directory before moving results.
- Permission requests: least privilege, just-in-time, narrowest mechanism (system pickers over broad storage) - see `permissions-playbook.md`.

## 8. Payments
- Digital goods/subscriptions in the app use Apple/Google billing (store rules); physical goods/services can use Razorpay/Stripe/etc.
- **Server-side** verification of purchase receipts and payment status; grant entitlements only from the server's verified state or a signature-verified webhook. The app's "payment success" screen is not proof.
- Prices and amounts computed on the server, never trusted from the client.
- Keep payment secrets server-only; use restricted API keys; log payment events immutably.
- Plan refunds, chargebacks and reconciliation. Payment abuse detection (card testing, promo and refund abuse, replayed receipts) is in `abuse-fraud.md`.

## 9. AI features
See `agents.md` section 8. Core: model keys server-side, per-user quotas, prompt-injection-aware design, no privileged actions from model output without server authorization, data minimisation to the vendor.

## 10. Dependencies and supply chain
Baseline rules below; SBOM, dependency provenance/integrity, signed releases, artifact verification and CI/CD supply-chain controls are in `supply-chain-and-updates.md` Part A.
- Fewer dependencies = fewer risks. Justify each one; prefer well-maintained, widely used packages; watch for typosquatted names.
- Commit lockfiles; install with `npm ci`; run `npm audit`/`pip-audit`; enable Dependabot/Renovate.
- Do not run install scripts from unknown packages; review postinstall scripts for new dependencies.
- Pin Docker base image versions; use minimal images; run containers as non-root; scan images.
- CI: least-privilege tokens, protected main branch, required reviews, no secrets in PR builds from forks.

## 11. Infrastructure and operations
- Put Cloudflare (or similar) in front of the API for TLS, DDoS and WAF rules.
- Firewall: only ports 80/443 public; SSH by key only, no root login, or use a managed platform.
- Separate staging and production; no production data in dev.
- Monitoring and alerts: error tracking (Sentry), uptime, auth anomalies, cost anomalies (cloud billing alerts, AI/SMS spend caps).
- Incident plan (one page): who decides, how to revoke keys, how to take the API offline, how to notify users and regulators if personal data leaks. The full recovery runbook and drills are in `disaster-recovery.md`.
- Regular updates for OS, runtime and dependencies.

## 12. Threat-model quick method (STRIDE)
List: **Assets** (accounts, personal data, money, content, API budget) -> **Actors** (anonymous, normal user, malicious user, insider, bot) -> for each data flow ask:
Spoofing - Tampering - Repudiation - Information disclosure - Denial of service - Elevation of privilege.
Write 10-20 abuse cases ("user A reads user B's orders", "bot drains the SMS budget", "attacker replays a payment webhook"), each with a mitigation and an owner. Red Team Agent tries to break each one before release. Give every case an ID (`T-nn`) and map it to controls and automated tests in `security/REGRESSION_MAP.json` so changes re-test it (`security-regression.md`).

## 13. Release checklist
- [ ] `scripts/secret_scan.py` clean; no secrets in git history, app bundle, logs
- [ ] All endpoints require auth unless intentionally public; ownership checks tested with two users
- [ ] Input validation + rate limits on every endpoint; limits on auth/SMS/AI endpoints
- [ ] Release build: not debuggable, backups off, cleartext off, logs stripped
- [ ] Tokens in secure storage; refresh rotation and revocation work
- [ ] Payments/entitlements verified server-side
- [ ] DB private; backups tested; least-privilege DB user
- [ ] Dependencies audited; lockfile committed
- [ ] Account deletion works end to end; privacy policy + store data-safety/privacy forms match real behaviour
- [ ] Monitoring, alerts and key-rotation steps documented
- [ ] Data classified; `DATA_MAP.md` and third-party register complete; no C3/C4 data in logs, analytics, URLs or push payloads
- [ ] RPO/RTO agreed; backups encrypted and delete-protected; restore drill done and logged; `RECOVERY_RUNBOOK.md` ready
- [ ] SBOM generated; vulnerability scan clean or triaged; CI hardened; release artifacts checksummed/signed; deploy verifies them
- [ ] `KEY_REGISTER.md` complete; rotation, revocation and recovery rehearsed; expiry calendar set
- [ ] Update client verifies signatures and rejects downgrades; staged rollout with halt criteria; kill-switches and minimum-version gate tested; rollback rehearsed
- [ ] Abuse cases, detection rules and response ladder in place; per-user and global cost budgets with hard caps
- [ ] Security regression map complete; affected + baseline cases pass; `SECURITY_REGRESSION.md` up to date
- [ ] Permission audit: declared == used == `PERMISSIONS.md`; no Tier C permission added without the user's approval
- [ ] Residual risks listed and accepted by the user

## 14. SECURITY_BRIEFING.md - what to tell the user
Always include, in the user's language and plain words:
1. **What is secret and what is public** in this project (the secrets map).
2. **Where to put each environment variable** (local `.env`, hosting dashboard, CI, EAS) with a step-by-step for their hosting provider; a ready `.env.example`.
3. **Never paste real keys into chat, screenshots, GitHub issues or the app code.** If it happens: rotate.
4. How to rotate each key.
5. What the app collects and why (privacy summary) and what the user must declare in the store forms.
6. Risks that remain (e.g. rooted phones, social-engineering, third-party outages) and how to monitor them.
7. Their ongoing responsibilities: updates, backups, reviewing alerts, access control for teammates, 2FA on GitHub, hosting, Google Play, Apple and payment accounts.
8. A warning about third-party tools/SDKs that collect data, and any financial or personal-data risk of services the app relies on. State clearly if something could cause financial or privacy harm.
9. **Data and privacy**: what is collected by class, why, where it is stored, who receives it (third-party register), retention, how deletion works, and what the store privacy forms must say (`DATA_MAP.md`).
10. **Recovery**: the agreed RPO/RTO in plain words, where backups live, who can restore, how often restore drills happen, where the runbook is kept, and what the user must do first in an incident.
11. **Supply chain and releases**: how dependencies are vetted and updated, where the SBOM and signatures are, which accounts must be protected (code host, package registries, CI, cloud, stores), and what to check before approving a release.
12. **Keys**: summary of the key register (what exists, owner, rotation schedule, expiry dates), how to revoke, how recovery works, and what happens if a signing key or a 2FA device is lost.
13. **Updates and rollback**: how rollout is staged, what each kill-switch does and who may flip it, how to stop a bad release and how to roll back.
14. **Abuse and fraud**: what is monitored, the response ladder, budgets and caps, and the weekly review.
15. **Security regression**: how the regression map works, the exact command to run after each change, where results are logged, and what could not be tested here.
16. **Permissions**: the permissions the app requests and why, and any high-risk permission deliberately not added (`PERMISSIONS.md`).
17. **Platforms**: for each target platform - accounts, signing certificates, distribution channel, and whether it was tested.


## 15. Deep-dive references
| Topic | File | Used in |
|---|---|---|
| Privacy by design, data classification, data map, third parties, retention | `data-privacy.md` | Phase 3, 6, 8 |
| Disaster recovery, RPO/RTO, backups, restore drills, runbook | `disaster-recovery.md` | Phase 6, 8, 9 |
| Supply chain (SBOM, provenance, CI/CD) and secure updates/rollback | `supply-chain-and-updates.md` | Phase 6-9 |
| Key lifecycle (generation to recovery) | `key-lifecycle.md` | Phase 6-9 |
| Abuse and fraud detection and response | `abuse-fraud.md` | Phase 6-8 |
| Continuous security regression | `security-regression.md` | Phase 6 onward, every change |
| Permission requests, tiers and code pattern | `permissions-playbook.md` | Phase 6-8 |
| Platforms and stack selection | `platform-matrix.md` | Phase 0, 6, 7 |
