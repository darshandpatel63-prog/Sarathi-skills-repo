# Security checklist (static review map)

Use as a map, not a form: skip sections that do not apply. For every hit record `file:line`, why it matters, and the fix.

## Contents
1. Secrets & configuration
2. Authentication & sessions
3. Authorization (access control)
4. Injection
5. Client-side & browser
6. Data protection & privacy
7. Files & uploads
8. API & business logic
9. Android
10. iOS
11. Server, deploy & infrastructure
12. Supply chain
13. Games
14. Watch-list by app type

---

## 1. Secrets & configuration
- Hard-coded API keys, passwords, tokens, signing keys, `.env`/keystore/`.pem` committed or shipped in the package.
- Keys with no restriction (Google/Maps/Firebase keys without package/referrer restriction).
- Debug mode, verbose errors, stack traces shown to users, default admin credentials, sample data left in.
- Secrets in git history (`git log -p | grep -i -E "key|secret|password"`) - rotate anything leaked; deleting the file is not enough.
- Fix pattern: env vars / secret manager, `.env.example` with fake values, `.gitignore`, rotate exposed keys.

## 2. Authentication & sessions
- Passwords hashed with bcrypt/argon2/scrypt (not plain, MD5, SHA1, or bare SHA256).
- Login/OTP/reset endpoints rate-limited; lockout or backoff; same message for "user not found" vs "wrong password".
- Reset/OTP tokens: random (crypto), expiring, single-use, bound to the account.
- Cookies: `HttpOnly`, `Secure`, `SameSite`. Session id rotated after login. Logout invalidates server-side.
- JWT: signature verified, algorithm pinned (no `none`), `exp` checked, strong secret, short lifetime + refresh rotation. Never trust claims the client can edit.
- OAuth: `state` + PKCE, redirect URIs exact-match.
- Phone-OTP apps: OTP length/expiry/attempt limit, SMS-pumping/cost abuse limit.

## 3. Authorization
- Every endpoint checks **on the server** who the caller is and whether they may touch **this** object (IDOR: `/orders/123` → try 124).
- Role/admin/premium flags come from the server/token, never from request body, hidden fields or app state.
- Mass assignment: user cannot set `role`, `isAdmin`, `price`, `balance` by adding fields.
- Admin routes and debug/test endpoints protected or removed. Multi-tenant data isolated.
- **Firebase/Supabase/BaaS**: Firestore/RTDB rules like `allow read, write: if true` = public database. Supabase tables without Row-Level Security. Public storage buckets. Check the rules files - this is the #1 app-dev breach cause.

## 4. Injection
- **SQL/NoSQL**: string-built queries; Mongo operators from user JSON (`{"$ne": ""}`); use parameters / schema validation.
- **Command**: `exec`, `system`, `shell=True` with user data.
- **Template (SSTI)**, **XXE**, **LDAP**, **path traversal** (`../`), **header/CRLF injection**, **log injection**.
- **Prompt injection** (LLM features): user/web/file content can override instructions; model output must not run code or call privileged tools unchecked; keep secrets out of prompts.
- Fix pattern: parameterize, allow-list validation, escape for the output context, least-privilege DB user.

## 5. Client-side & browser
- XSS sinks: `innerHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`, unsanitized markdown, `javascript:` URLs.
- CSP, `frame-ancestors` (clickjacking), CSRF tokens/SameSite on state-changing requests, CORS not `*` with credentials.
- `postMessage` origin checks, open redirects, `target=_blank` without `noopener`.
- Secrets/tokens in `localStorage`; sensitive data in URLs; client-only validation (must be repeated on the server).
- Source maps and API keys shipped in front-end bundles.

## 6. Data protection & privacy
- HTTPS everywhere + HSTS; no mixed content; no cleartext traffic in apps.
- Sensitive data encrypted at rest where it matters; passwords never logged; PII not in logs/analytics/crash reports.
- Collect the minimum; retention and deletion path; backups protected.
- Privacy policy, consent (GDPR/UMP, India DPDP), children's rules (COPPA/Families), store data-safety forms accurate.

## 7. Files & uploads
- Validate by content (magic bytes) and size, not extension/MIME header; random names; store outside web root; no execution permission.
- Archive extraction: zip-slip (`../` entries), zip bombs. SVG/HTML uploads can contain scripts. Image libraries kept updated.
- Download endpoints: authorization + path normalization.

## 8. API & business logic
- Rate limits and pagination caps; request size limits; timeouts.
- Price/quantity/discount/coupon tampering; negative numbers; integer overflow; race conditions (double spend, coupon reused in parallel); replay; missing idempotency keys.
- Anything "paid" must be verified **server-side**: purchases (Play/App Store receipts), subscriptions, rewarded-ad rewards (server-side verification), licence checks.
- Webhooks: verify signature and replay window.
- SSRF: server fetching user-supplied URLs (block internal/metadata IPs).

## 9. Android
- Release build: `debuggable=false`; `allowBackup=false` (or rules); no cleartext (`usesCleartextTraffic=false` + network security config); R8/ProGuard enabled.
- Components: `android:exported` explicit; exported ones protected by permission and validate every Intent extra; deep links validated; `PendingIntent` immutable; `FileProvider` paths narrow; no `MODE_WORLD_*`.
- WebView: JS only for trusted content; no `addJavascriptInterface` with untrusted pages; `setAllowFileAccess(false)`; validate URLs; no `onReceivedSslError → proceed()`.
- Storage: tokens/keys in Keystore / EncryptedSharedPreferences, not plain prefs/files/SQLite; nothing sensitive on external storage or in logs; clipboard care; `FLAG_SECURE` on sensitive screens.
- Network: TLS validation intact (no trust-all), optional certificate pinning (with a rotation plan).
- Anti-tamper (root/emulator/hook/repackage detection, Play Integrity API) is **defence in depth only** - the real security must live on the server because client checks can be bypassed. Never put the secret/licence logic only in the app.
- Signing keys protected; Play App Signing; version/build config separate for debug vs release.
- Permissions: only what is needed, runtime-requested with rationale; avoid `MANAGE_EXTERNAL_STORAGE`, `SYSTEM_ALERT_WINDOW`, SMS/call-log unless essential.

## 10. iOS
- ATS not disabled (`NSAllowsArbitraryLoads`); secrets in Keychain, not `UserDefaults`; Universal Links/URL schemes validated; pasteboard and screenshot-snapshot care; data-protection classes; jailbreak detection = defence in depth only.

## 11. Server, deploy & infrastructure
- Security headers: `Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, HSTS.
- Directory listing off, error pages generic, admin panels not on guessable public paths, CORS tight.
- Containers: non-root, no secrets baked into images, minimal base image, pinned versions.
- CI/CD: secrets masked, least-privilege tokens, no `curl | bash` from untrusted sources.
- Logging/monitoring and alerting exist; backups tested; dependencies patched.

## 12. Supply chain
- Lock files committed; versions pinned; no typosquatted names; review `postinstall` scripts; remove unused deps; check maintainers/activity.
- Run: `npm audit` / `pip-audit` / `./gradlew dependencyCheckAnalyze` / `composer audit` / `cargo audit` (needs network - otherwise give the user the command).
- Ad/analytics SDKs: check permissions they add and the data they collect.

## 13. Games
- Never trust the client: scores, currency, inventory, level progress, "premium" flags must be validated server-side for any online/competitive/paid element.
- Save files: sign/encrypt only as a speed bump; assume tampering. IAP receipts verified on server. Leaderboards: sanity checks + server-side replays for top scores.
- Memory-editing and speed hacks cannot be fully stopped client-side; design the economy so cheating cannot hurt other players or revenue.

## 14. Watch-list by app type (top things to check first)
- **Static website**: third-party scripts, forms (spam/XSS), HTTPS/HSTS, exposed `.git`/backup files, outdated JS libs.
- **Web app / SaaS**: authz on every endpoint (IDOR), session/JWT handling, CSRF/XSS, rate limits, multi-tenant isolation, file uploads, secrets.
- **API backend**: auth on all routes, input validation, rate limiting, pagination, SSRF, verbose errors, CORS, dependency CVEs.
- **Android app**: debuggable/backup/cleartext flags, exported components, WebView, local storage of tokens, server-side checks for anything paid, BaaS rules, crash on launch (ads App ID, ABIs, permissions).
- **iOS app**: ATS, Keychain, URL schemes, privacy manifests/usage strings, BaaS rules.
- **E-commerce / payments**: server-side price calculation, webhook signature, no card data stored (use the provider), refund/coupon abuse, PCI scope.
- **Chat / social**: authz on rooms/messages, spam/abuse limits, media upload checks, report/block, privacy of user data, minors' safety.
- **AI/LLM app**: prompt injection, secrets in prompts, tool permissions, output sanitization, cost abuse limits, PII sent to the model.
- **Desktop/Electron**: `nodeIntegration` off, `contextIsolation` on, remote content loading, auto-update signature checks, IPC input validation.
- **Game**: see section 13.
