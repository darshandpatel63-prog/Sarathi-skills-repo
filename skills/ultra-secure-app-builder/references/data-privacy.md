# Privacy by Design and Data Classification (Phases 3, 6, 8)

Principle: data you never collect cannot leak, be subpoenaed, be sold by a vendor or be stolen from a backup. Decide what is collected, why, where it goes and when it dies **before** building, and keep the answers current as features change.

## Contents
1. When to use it
2. Classification levels
3. Data map (`DATA_MAP.md`)
4. Minimisation defaults
5. Third-party sharing register
6. Retention and deletion
7. Consent and transparency
8. Privacy impact quick check
9. Store forms and laws
10. Checklist

## 1. When to use it
- Phase 6: build `DATA_MAP.md` and the third-party register before the schema and API are designed; Security Controller and Privacy & Compliance Agent review at Gate B.
- Phase 3: every extra must state what new data it collects.
- Any later change (new field, SDK, permission, analytics event): update the map in the same change (the regression map treats this as a trigger).
- Tier 1 apps with no accounts and no network: a half-page map is enough - but still say "no data leaves the device" and prove it (no network permission, no analytics SDK).

## 2. Classification levels
| Class | Examples | Storage | Logs and analytics | Third parties | Default retention |
|---|---|---|---|---|---|
| **C0 Public** | Marketing text, public content | Anywhere | Allowed | Allowed | As needed |
| **C1 Internal** | Non-personal app metrics, feature flags | Server | Allowed | Processors under terms | 12-24 months |
| **C2 Personal** | Name, email, phone, username, IP, device/installation ID, coarse location | Server with encryption at rest; client secure storage if cached | Pseudonymise; never raw in logs | Only named processors | Until account deletion + short legal tail |
| **C3 Sensitive** | Precise location, contacts, photos/video/audio, health, finances/ID documents, biometrics, children's data, political/religious/sexual data, private messages | Encrypted at rest, field-level encryption where warranted, strict access control, audit log | **Never in logs or analytics** | Avoid; if unavoidable, minimum fields + explicit consent + agreement | As short as the feature allows; user-deletable |
| **C4 Secrets** | Passwords, tokens, API keys, private keys, OTPs, recovery codes | Hashed (passwords/OTPs) or KMS/secret manager/keystore | **Never** | **Never** | Shortest possible; rotate (`key-lifecycle.md`) |

Rules by class:
- Biometric templates never leave the device; use the OS biometric API only to unlock a local secret.
- Classify at the *field* level, and mark the highest class of the combination (e.g. name + location history becomes C3).
- Different classes live in different tables/stores where practical, with separate access rights, so a leak of one does not expose the other.

## 3. Data map (`DATA_MAP.md`)
One row per data element. Keep it short enough to read on a phone; use one row per field group.
| Data | Class | Source | Purpose | Lawful basis / consent | Stored where (client / server / vendor) | Protection | Who can access | Retention | Deletion method (incl. backups) | Shared with | User control |
|---|---|---|---|---|---|---|---|---|---|---|---|
Add a short flow note for each cross-border transfer and each place data leaves the device. Every permission in `PERMISSIONS.md` points to rows here.

## 4. Minimisation defaults (apply unless the user explicitly needs otherwise)
1. Collect nothing by default; each field must name its feature and purpose.
2. Process on the device first; send the server the result, not the raw input.
3. Coarse over precise (city not GPS), aggregate over individual, hash/tokenise identifiers where possible.
4. No advertising ID, no cross-app tracking, no fingerprinting. Analytics are anonymous or opt-in, with a no-analytics build option for sensitive apps.
5. Do not ask for phone/email/real name/date of birth/contacts unless a locked feature needs it; allow guest use where it makes sense.
6. Strip metadata from uploads (EXIF location, document author); do not store originals if derivatives suffice.
7. Purpose limitation: data collected for one purpose is not reused for another without a new notice/consent.
8. Short retention with automatic deletion jobs; user-initiated deletion is real deletion.
9. Keep identity data apart from activity/content data; pseudonymous IDs in logs and analytics.
10. Never place C3/C4 data in URLs, push payloads, crash reports, analytics events, clipboard history or screenshots.
11. Support-access to user data is limited, logged and time-boxed.

## 5. Third-party sharing register
Every SDK, API, analytics tool, ad network, crash tool, payment processor, LLM vendor and cloud service is listed:
| Vendor / SDK | Data sent (classes) | Purpose | Region | Terms / data processing agreement | Can it be disabled? | Privacy-label impact |
|---|---|---|---|---|---|---|
Rules: justify each entry; default to the lowest-data option; read what the SDK collects (network inspection, documentation) rather than trusting marketing; no SDK is added silently - an SDK needed by a locked feature is listed in the register, an SDK for an extra goes through the Phase 3 gate. Warn the user plainly about any vendor that collects, sells or profiles personal data.

## 6. Retention and deletion
- Define a retention period per class and per table; implement scheduled deletion/anonymisation jobs; test them.
- Account deletion removes or irreversibly anonymises everything except what the law requires you to keep (e.g. invoices) - document the exceptions.
- Backups: deleted data ages out of backups within a stated window (match the backup retention in `disaster-recovery.md`); per-user encryption keys that can be destroyed ("crypto-shredding") are an option for high-sensitivity data. Tell users the window honestly.
- Export: provide a readable export where laws require or where it builds trust.
- Logs: rotate and redact; do not keep personal data in logs beyond the shortest useful period.

## 7. Consent and transparency
- Just-in-time notices at the moment of collection; permission rationale strings are honest and specific.
- Record consent (what, when, version) where laws need it; allow withdrawal as easily as granting.
- Privacy policy and store forms describe actual behaviour, generated from the data map, not from templates.
- Children or likely-minor users: apply the strictest defaults, avoid profiling, check age-related rules and store family policies.

## 8. Privacy impact quick check (DPIA-lite)
Run it for any C3 data, minors, large-scale tracking, automated decisions or AI profiling. Answer in one or two lines each: What is collected and why? Is there a less intrusive way? Who sees it? What is the worst realistic harm if it leaks? What controls reduce it? What can the user do? Record the answers in the Blueprint risk register.

## 9. Store forms and laws
- Google Play Data Safety, Apple privacy labels and permission purpose strings must match `DATA_MAP.md`, including data collected by SDKs.
- Laws depend on where users live and where you operate (for example India's DPDP Act, GDPR, children's privacy laws). Name the likely applicable ones, say you are not a lawyer, and recommend legal review for sensitive or large-scale apps. Verify current requirements by search.

## 10. Checklist
- [ ] Every field classified C0-C4; C3/C4 handling rules applied
- [ ] `DATA_MAP.md` complete and matches the schema, API and permissions
- [ ] Third-party register complete; each vendor justified; no unlisted SDK in the lockfile
- [ ] No C3/C4 data in logs, analytics, URLs, push payloads, crash reports
- [ ] Retention jobs and account deletion tested, backups addressed
- [ ] Consent and notices implemented; store forms match
- [ ] DPIA-lite done where needed
