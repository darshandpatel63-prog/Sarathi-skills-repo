# Disaster Recovery (Phases 6, 8, 9)

A backup you have never restored is a hope, not a backup. Plan recovery before launch: how much data can be lost (RPO), how long the app can be down (RTO), how backups are protected, how restores are tested, and what the person on call does at 3 a.m.

## Contents
1. Recovery objectives (RPO/RTO)
2. What must be recoverable
3. Backup design and encryption
4. Restore testing and drills
5. Recovery runbook (`RECOVERY_RUNBOOK.md`)
6. Failure scenarios
7. Local-only and offline apps
8. Degraded mode
9. Checklist

## 1. Recovery objectives (RPO/RTO)
Define them per component with the user, in plain words ("if the database dies, how much recent data can we afford to lose, and how long can users wait?"). Costs rise sharply as targets shrink, so show the trade-off.
| Tier | Components | Suggested starting target (confirm with the user) |
|---|---|---|
| 1 Critical | Accounts, payments/entitlements, core user data | RPO minutes (point-in-time recovery), RTO a few hours |
| 2 Important | User content, files, settings | RPO up to 24 h, RTO up to 24 h |
| 3 Rebuildable | Caches, search indexes, derived data, analytics | No backup; rebuild from Tier 1/2 |
Record the agreed values in `BLUEPRINT.md` and `RECOVERY_RUNBOOK.md`. Do not promise targets the budget and design cannot meet; mark what has been *measured* in a drill versus *assumed*.

## 2. What must be recoverable
Databases and object storage; infrastructure definitions (IaC/config); **secrets and keys** (through the secret manager/KMS recovery paths, never in plaintext backups - see `key-lifecycle.md`); signing keys and store accounts; DNS/domain/registrar access; source repositories and CI configuration (keep a mirror); the runbook itself (stored where it is reachable when production is down); user-visible client data for local-only apps (section 7). Backups are useless without the keys to decrypt them - recovery of keys is tested too.

## 3. Backup design and encryption
1. **3-2-1 rule**: at least 3 copies, on 2 different kinds of storage, 1 in a different account/region/provider.
2. **Point-in-time recovery** for the primary database; scheduled full + incremental for the rest.
3. **Immutable/object-lock or versioned storage** so ransomware, a compromised app credential or a human mistake cannot delete or overwrite backups. The credential the app uses must not be able to delete backups.
4. **Encrypt backups** at rest and in transit with keys held in a KMS, separate from the data and from the production credentials; keep an independent, tested recovery path for those keys.
5. **Integrity checks**: checksums/verification on every backup; alert on failed or missing backups (a silent backup failure is the usual root cause of "we had backups").
6. **Retention** matches the privacy plan: backups age out within the window stated in `DATA_MAP.md` so deleted users do disappear eventually.
7. **Access**: separate, least-privilege, logged, MFA-protected; restore rights limited to a named few.
8. Back up configuration and infrastructure state too, so an environment can be rebuilt, not just its data.
9. Use the provider's managed backups where they exist, but verify what they cover and how long they keep data; do not assume.

## 4. Restore testing and drills
| What | When | Pass condition |
|---|---|---|
| Automated restore of the latest backup into a scratch environment + smoke tests | Before first release, then at least monthly | Restored data loads, the app's core flows work, record counts/checksums sensible |
| Full recovery drill (new environment from scratch using only the runbook and backups) | Before release for Tier 2-3 apps, then at least twice a year and after major architecture or schema change | Measured RTO/RPO within targets; secrets/keys recoverable; runbook steps correct |
| Key/credential recovery drill | With each full drill | Encrypted backup restored using only documented key recovery |
| Tabletop for breach/ransomware | Yearly | Team knows who decides, what is revoked, who is told |
Record each result (date, scenario, measured RTO/RPO, problems, fixes) in `DR_DRILL_LOG.md`. A failed drill is a finding with an owner and a deadline, not a footnote. During the build, run at least one real restore before Gate D and mark it in the Blueprint.

## 5. Recovery runbook (`RECOVERY_RUNBOOK.md`)
Write it so a tired person can follow it:
1. **Roles and contacts**: incident lead, who can approve a rollback/kill-switch, who talks to users, vendor support links. Include a backup contact.
2. **Severity levels** and what each triggers.
3. **Decision tree** by symptom: outage, data corruption, accidental deletion, credential/key compromise, ransomware, region/provider failure, bad release, third-party outage.
4. **Per-scenario steps** with exact commands or console paths (no secrets in the file - reference the secret manager), expected output, and a verification step after each stage.
5. **Containment first** for security incidents: revoke sessions/keys, block the abuse, preserve logs, then rebuild from known-good artifacts and restore data - never restore onto a still-compromised system.
6. **Verification checklist** before declaring recovery: smoke tests, data sanity checks, monitoring green, queues drained, scheduled jobs resumed.
7. **Communication templates** for users, store/regulator notices where required, and the internal status page.
8. **After-action review**: timeline, root cause, what failed, fixes with owners, update runbook, add regression tests (`security-regression.md`).
Keep a printed/offline copy or one hosted outside the production environment.

## 6. Failure scenarios (each needs a runbook entry or an explicit N/A)
| Scenario | First move |
|---|---|
| Database corruption or bad migration | Stop writes, restore to point-in-time before the change, replay safely |
| Accidental deletion | Restore the affected scope from backup into a side environment, copy back |
| Ransomware / compromised cloud credentials | Contain, rotate everything, rebuild clean, restore from immutable backups |
| Region/provider outage | Fail over or restore into another region (only if designed and tested) |
| Signing key or store account lost/compromised | Follow `key-lifecycle.md` and `supply-chain-and-updates.md` revocation steps |
| Bad release | Halt rollout, kill-switch, roll back or hotfix (`supply-chain-and-updates.md` Part B) |
| Third-party outage (auth, payments, SMS, AI) | Degrade gracefully, queue or retry, communicate |
| Domain or DNS loss | Registrar recovery steps, lock and 2FA on the registrar |

## 7. Local-only and offline apps
- Provide user-controlled export and import (encrypted if sensitive) so a lost or reset device is not data loss.
- Versioned local database migrations; take a copy of the local database before migrating; keep it until the new version is confirmed working.
- If data syncs to your servers, define conflict rules and test restore-from-server on a fresh install.
- Tell users clearly what is and is not backed up by the OS (OS backups may be disabled by security settings such as `allowBackup=false`).

## 8. Degraded mode
Design the app to survive partial failure: read-only mode, cached content, queued writes, clear in-app status message, feature kill-switches (Part B of `supply-chain-and-updates.md`), maintenance mode that blocks writes but keeps reads. Never fail open on security checks during an outage.

## 9. Checklist
- [ ] RPO/RTO agreed per tier and written down
- [ ] Backups: 3-2-1, encrypted, immutable or delete-protected, monitored
- [ ] Backup keys recoverable independently; recovery tested
- [ ] Automated restore test passing; full drill done and logged (`DR_DRILL_LOG.md`)
- [ ] `RECOVERY_RUNBOOK.md` complete with owners and contacts, stored off-production
- [ ] Degraded mode and kill-switches defined
- [ ] Backup retention consistent with `DATA_MAP.md` deletion promises
