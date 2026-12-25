# Cryptographic Key Lifecycle (Phases 6, 7, 8, 9)

Every key and credential has a life: it is born, stored, used, rotated, possibly revoked, expires and is destroyed - and it can be lost. Plan the whole life before the first key exists. This file covers cryptographic keys, signing keys, tokens' signing keys, encryption keys and API credentials. Secret *classification* and the "nothing secret in the app" rule stay in `security-checklist.md` section 2.

## Contents
1. Key register (`KEY_REGISTER.md`)
2. Algorithms and libraries
3. Generation
4. Storage
5. Separation
6. Rotation
7. Revocation and compromise
8. Expiry calendar
9. Recovery procedures
10. Checklist

## 1. Key register (`KEY_REGISTER.md`) - never contains key values
| Key ID | Purpose | Type / algorithm | Where it lives | Environment | Owner | Created | Rotation interval | Expires | Who can use it | Depends on it | Revocation steps | Recovery steps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
Include: JWT/session signing keys, data-encryption keys (DEKs) and key-encryption keys (KEKs), backup encryption keys, TLS certificates, webhook secrets, third-party API keys, DB credentials, push-notification keys, app signing and upload keys, Apple/Windows certificates, update-signing key, SSH/deploy keys, user-held keys (if end-to-end encryption).
Every key has one named owner and one documented way to replace it.

## 2. Algorithms and libraries
- Use vetted libraries and platform crypto (libsodium, Google Tink, OS crypto APIs, well-maintained language libraries). **Never invent or hand-roll cryptography.**
- Current sensible defaults (verify against current guidance such as NIST/OWASP before use): AEAD encryption with AES-256-GCM or ChaCha20-Poly1305; signatures with Ed25519 or ECDSA P-256; key agreement with X25519; hashing with SHA-256 or stronger; password hashing with argon2id; key derivation with HKDF; RSA only when required and then at least 3072 bits.
- Avoid MD5/SHA-1 for security, ECB mode, static or reused nonces/IVs, home-made protocols, unauthenticated encryption, non-constant-time secret comparison.
- For data that must stay confidential for many years, note post-quantum risk in the Blueprint and prefer libraries/protocols with a migration path; do not adopt unproven algorithms ad hoc.
- Make algorithms and key IDs (`kid`) explicit in stored formats so you can migrate later (crypto agility).

## 3. Generation
- Only from a cryptographically secure random source (OS CSPRNG, KMS, HSM, secure enclave, Keystore/Keychain). Never `Math.random`, timestamps or human-chosen strings.
- Generate production keys **inside** the KMS/HSM/secure hardware where possible, marked non-exportable; otherwise on a trusted, clean system, then move straight to the secret store and wipe the source.
- Production keys are never generated or held on developer phones/laptops, pasted into chat, or committed.
- Derive keys from passwords only through a proper KDF (argon2id/scrypt/PBKDF2 with strong parameters), with unique salts.
- Each key has exactly one purpose, set at creation.

## 4. Storage
| Where | Do | Don't |
|---|---|---|
| Server | KMS / cloud secret manager / dedicated vault; **envelope encryption** (DEK encrypts data, KEK in KMS wraps DEK); per-purpose and, for sensitive data, per-tenant or per-user DEKs | Keys in source, images, plain env files on disk, logs, or the same database row as the data they protect |
| Mobile | Keystore / Keychain / Secure Enclave, non-exportable, `...ThisDeviceOnly`, biometric/auth-bound for high value | AsyncStorage, SharedPreferences/UserDefaults in plaintext, files |
| Desktop | Keychain (macOS), Credential Manager/DPAPI (Windows), Secret Service (Linux) | Plaintext config files; silent fallback to plaintext when no keyring exists - show a clear message instead |
| Offline signing/root keys | Hardware token or offline encrypted media in two physically separate places | A single USB stick; unprotected cloud drive |
Access to production secrets is least-privilege, MFA-protected and logged. Never print keys or tokens in logs or error messages.

## 5. Separation
1. **By purpose**: signing keys, encryption keys, authentication keys and backup keys are different keys.
2. **By environment**: dev, staging and production never share keys; production keys never appear outside production.
3. **By service/tenant**: each service has its own credentials and scopes; high-value data uses its own DEK.
4. **By duty**: the update-signing key, the CI deploy credential, the store signing key and the backup key are held by different identities; no single person or system can sign, deploy *and* delete backups.
5. **Third-party keys**: one key per environment, with the narrowest scope the provider offers (restricted keys, IP/app restrictions).
6. Client-visible values are classified: public by design (restricted by package name/SHA/bundle ID/RLS) versus secret (server only).

## 6. Rotation
Suggested starting intervals (confirm with the user and any compliance requirement; shorter for higher risk):
| Key | Rotate |
|---|---|
| JWT/session signing keys | About every 90 days, plus on suspicion; publish keys by `kid` so old tokens still verify until they expire |
| Data-encryption keys | Re-wrap under a new KEK regularly; re-encrypt data lazily or in batches on a schedule or after exposure |
| Database and service credentials | About every 90 days, or use short-lived dynamic credentials |
| Third-party API keys | About every 90 days, and whenever someone with access leaves |
| TLS certificates | Automated renewal (ACME), short lifetimes |
| Release/app signing, update-signing keys | Long-lived and heavily protected; rotation procedure written and rehearsed |
| Backup encryption keys | Per policy, with old keys retained as long as old backups exist |
Zero-downtime rotation pattern: **add new -> accept both -> start using new -> retire old after the longest token/lifetime has passed -> destroy old**. Automate it; run a **rotation drill** in staging each release cycle and after changing key code (this is a regression-map trigger).
Rotation must never be blocked by "we don't know where it's used" - the register's *Depends on it* column prevents that.

## 7. Revocation and compromise
Triggers: suspected leak (git, chat, screenshot, log, CI), departed team member, lost device holding keys, vendor breach, cryptographic weakness found.
Steps, in order: (1) contain - disable or restrict the key; (2) rotate - issue replacement and deploy; (3) invalidate what it protected - revoke sessions/refresh tokens, block old webhook signatures, reject old update signatures; (4) if an encryption key was exposed, re-encrypt data and treat previously encrypted backups as exposed if their keys leaked; (5) review logs for misuse; (6) notify users/regulators/vendors as the law and contract require; (7) record the incident and add regression tests.
Platform specifics: Play upload-key reset via Play support; revoke/replace Apple certificates and profiles; revoke Windows code-signing certificate with the issuer; publish a key-revocation notice and new key through a channel that does not depend on the compromised key; plan **certificate-pinning rotation** with backup pins so a rotation never locks users out.

## 8. Expiry calendar
Maintain a dated list (calendar reminders or monitoring): TLS certificates, Apple certificates/provisioning profiles, push keys, Windows signing certificate, domain registrations, API keys with expiry, store developer-account renewals, OAuth client secrets. Alerts at 60, 30 and 7 days; prefer automatic renewal; an expired key must never be the first sign that a calendar was needed.

## 9. Recovery procedures (written in the runbook, tested)
- **KMS/secret manager**: documented recovery and access path if the primary account/region is unavailable; backups of key material only in encrypted, access-controlled form.
- **Root/offline keys**: m-of-n custody (e.g. Shamir split) or two sealed copies in separate locations; named custodians; periodic check that copies are readable.
- **Signing keystores**: encrypted backups in two places, with the passphrase stored separately; keep the Play upload key/Apple account recovery details current.
- **Locked-out humans**: recovery codes stored offline for code host, cloud, stores, registrar, password manager; at least two admins.
- **User-held keys (end-to-end encryption)**: if the user loses the key, the data is unrecoverable by design - say so clearly, offer an optional recovery key the user stores themselves, and never add silent server escrow.
- **Backups' keys**: test restoring an encrypted backup using only documented key recovery (`disaster-recovery.md` drills).

## 10. Checklist
- [ ] `KEY_REGISTER.md` complete (no values), every key has owner, location, interval, revocation and recovery steps
- [ ] Vetted algorithms/libraries; no custom crypto; algorithm and `kid` explicit in formats
- [ ] Generation in KMS/HSM/secure hardware or equivalent; none on dev machines for production
- [ ] Envelope encryption on the server; non-exportable hardware-backed storage on clients
- [ ] Keys separated by purpose, environment, service and duty
- [ ] Rotation automated and drilled; dual-accept overlap works; old tokens/keys retire cleanly
- [ ] Revocation steps rehearsed; pinning has backup pins
- [ ] Expiry calendar with alerts
- [ ] Recovery procedures documented and tested; no single person holds every key
