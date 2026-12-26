# Security by plan, tier and app type

Use when the user shares an **idea/plan/blueprint** (before or during building) and asks "what security should I have?", or when you need to recommend a security level in a report. Output = a concrete, prioritized list, not generic advice.

## Contents
1. Threat-model a plan in 6 steps
2. Feature → risk → control table
3. Security tiers (pick one)
4. Budget / hosting-plan notes
5. Output template

---

## 1. Threat-model a plan in 6 steps
1. **Assets** - what is worth stealing or breaking? (user accounts, personal data, payments, content, API keys, uptime, reputation, ad revenue)
2. **Actors** - normal users, curious users, cheaters, spammers/bots, competitors, malicious insiders, automated scanners, (for finance/health) targeted attackers.
3. **Entry points** - login, signup, forms, APIs, file uploads, deep links, webhooks, admin panel, third-party SDKs, the app package itself.
4. **Trust boundaries** - where data crosses from untrusted (client, internet, third party) to trusted (server, DB). Every crossing needs validation + authorization.
5. **Abuse cases** - for each feature: "how would someone misuse this for free stuff, other people's data, or to break it?"
6. **Rank** by (impact × likelihood × ease) → top controls first.

## 2. Feature → risk → control (extend as needed)
| Planned feature | Main risks | Must-have controls |
|---|---|---|
| Login / signup | credential stuffing, weak passwords, enumeration | hash (argon2/bcrypt), rate limit, email/OTP verification, MFA option, generic errors |
| Phone OTP | SMS cost abuse, brute force | per-number/IP limits, OTP expiry + attempt cap, captcha/App Check |
| User profiles / data | IDOR, privacy leaks | server-side authz per object, minimal data, delete-account flow |
| Payments / subscriptions | price tampering, fake receipts, refund abuse | server computes price, verify receipts/webhooks server-side, use provider hosted checkout, no card storage |
| File/image upload | malware, XSS via SVG, storage abuse | content-type check by bytes, size caps, random names, private bucket, scanning if needed |
| Chat / comments / social | spam, harassment, XSS, minors' safety | escaping, rate limits, report/block, moderation, age rules |
| Search / filters | injection, scraping, expensive queries | parameterized queries, pagination caps, throttling |
| Admin panel | takeover = total loss | separate auth, MFA, IP/allow-list, audit log, not on guessable path |
| Notifications / email | spoofing, spam, cost | SPF/DKIM/DMARC, rate limits, signed links |
| AI / LLM feature | prompt injection, data leaks, cost abuse | no secrets in prompts, tool allow-list, output sanitize, per-user quotas |
| Ads | account ban, crash, fake rewards | policy compliance, consent, SSV for rewards, wrapped SDK init |
| Location / camera / mic | privacy, store rejection | runtime permission + rationale, minimal retention |
| Offline mode / local DB | data theft from device | encrypt sensitive local data, Keystore/Keychain, no secrets in prefs |
| Public API for others | abuse, scraping | API keys, quotas, versioning, signed requests |
| Multiplayer / leaderboards | cheating | server-authoritative state, validation |

## 3. Security tiers (pick one and say why)
**Tier 0 - Learning / personal project (no real users, no real data)**
HTTPS if deployed, no secrets in code, `.gitignore` for env/keys, basic input validation, keep dependencies updated, never reuse real passwords in test data.

**Tier 1 - MVP / early users (some accounts, low-sensitivity data, small revenue)**
Tier 0 + password hashing + rate limits on login/OTP, server-side authorization on every route, security headers, CORS restricted, BaaS rules locked down, error monitoring (Sentry/Crashlytics), automated dependency alerts, privacy policy + consent, basic backups, signed release builds.

**Tier 2 - Production (paying users, personal data, public growth)**
Tier 1 + MFA option, audit logging, WAF/bot protection, secrets manager + key rotation, encrypted sensitive data at rest, CI with SAST/dependency/secret scanning, staging environment, tested backups + restore, incident-response plan, pen-test before big launches, store data-safety/privacy forms verified, Play Integrity/App Attest as defence in depth, server-side verification of all paid state.

**Tier 3 - Regulated / high-risk (payments, health, finance, children, government, large user base)**
Tier 2 + compliance mapping (PCI-DSS via hosted payments, HIPAA/GDPR/DPDP/COPPA as applicable), data-protection impact assessment, least-privilege access with reviews, encryption with managed keys, formal vulnerability management, independent security audit/pen-test, logging with retention, vendor/SDK risk review, disaster recovery drills.
(Name the regulation as a pointer and tell the user to confirm obligations with a qualified professional - do not give legal advice.)

## 4. Budget / hosting-plan notes
- **Free tiers** (Firebase Spark, Supabase free, Vercel hobby, free hosting): security rules are still *your* job - the default "test mode" rules are open to everyone; lock them before sharing the link. Expect limited logging/backups and no SLA; do not store sensitive data there without a plan to move up.
- **Shared hosting / cPanel**: keep software updated, disable directory listing, protect `/admin`, never leave `phpinfo()`/backup files, use latest PHP, separate DB user with least privilege.
- **VPS/self-hosted**: firewall (only needed ports), SSH keys only, automatic security updates, fail2ban or equivalent, non-root services, TLS via Let's Encrypt, backups off-box.
- **Cloud (AWS/GCP/Azure)**: least-privilege IAM, no public buckets by default, budget alerts (cost abuse is an attack), secrets manager, logging on.
- **Low budget priorities** (most protection per rupee/dollar): (1) lock BaaS/DB rules, (2) never trust the client, (3) hash passwords + rate limit, (4) keep secrets out of code, (5) HTTPS + headers, (6) updates + backups, (7) crash/error monitoring.

## 5. Output template (answer in the user's language)
```
Project type & data: <what it is, what data it holds>
Recommended tier: <0-3> because <one line>
Top 5 risks for THIS plan: 1… 2… 3… 4… 5…
Must-do before launch: <checklist, ordered>
Do next (after launch): <checklist>
Can wait: <list>
Architecture advice: <where checks must live (server), what NOT to do on the client>
Watch-outs for your app type: <from security-checklist.md section 14>
Open questions: <max 2>
```
