# Continuous Security Regression (Phases 6, 7, 8, and every later change)

Rule: **whenever a feature or security-sensitive code changes, re-test the affected threat-model cases and security controls automatically - before calling the change done.** Security properties silently break when someone "just fixes" something else; this loop catches that.

## Contents
1. Artifacts
2. The regression map
3. Triggers
4. The loop (what Claude does after every change)
5. Test types
6. CI integration and phone-only reality
7. Ownership and gates
8. Evidence log
9. Checklist

## 1. Artifacts
| File | Purpose |
|---|---|
| `security/REGRESSION_MAP.json` | Machine-readable map: threat case -> controls -> tests -> trigger paths |
| `docs/SECURITY_REGRESSION.md` | Human-readable log: what changed, which cases ran, results |
| `scripts/security_regression_map.py` (bundled with this skill; copy into the project) | Lists affected cases for a set of changed files and optionally runs their tests |
Threat IDs (`T-nn`) come from the threat model (`security-checklist.md` section 12 and `abuse-fraud.md`); control IDs (`C-nn`) name the mitigation; they appear in the Blueprint Feature Map, the map and the test names so everything links.

## 2. The regression map
```json
{
  "version": 1,
  "baseline": [
    {"id": "B-01", "title": "Secret scan clean", "tests": ["python scripts/secret_scan.py ."]},
    {"id": "B-02", "title": "Dependency audit", "tests": ["npm audit --audit-level=high"]}
  ],
  "cases": [
    {
      "id": "T-07",
      "title": "User A cannot read user B's orders (IDOR/BOLA)",
      "controls": ["C-12 ownership check", "C-13 deny-by-default guard"],
      "paths": ["apps/api/src/modules/orders/**", "apps/api/src/common/guards/**"],
      "tests": ["npm --prefix apps/api test -- authz/orders"],
      "tags": ["authz", "F3"]
    },
    {
      "id": "T-21",
      "title": "Declared permissions match the allow-list",
      "controls": ["C-30 permission audit"],
      "paths": ["**/AndroidManifest.xml", "**/Info.plist", "**/*.entitlements", "docs/PERMISSIONS.md"],
      "tests": ["node scripts/check-permissions.js"],
      "tags": ["permissions"]
    }
  ]
}
```
- `paths` are glob patterns of files whose change should re-run the case (`**` matches any directories).
- `tests` are commands that exit non-zero on failure. Use `"manual"` as a test entry only with an owner and a reason, and keep that list short.
- `baseline` entries always run on every change.
- Every new threat case must have at least one automated test or an explicit `manual` entry. Keep the map in step with the Blueprint.

## 3. Triggers (any of these means "re-run the affected cases")
- Authentication, sessions, tokens, OTP, password reset
- Authorization: guards, policies, RLS, roles, ownership queries
- Input validation schemas, serialization, file/archive/image parsing, uploads, downloads
- Crypto code, key handling, secrets/config/env files, key rotation logic
- Payments, entitlements, webhooks, receipts, pricing
- Permissions: manifests, plists, entitlements, MSIX/Flatpak/Snap manifests, permission code
- Network layer: CORS, headers, TLS/pinning, API gateway/rate limits, deep links, IPC, WebViews
- Data: schema/migrations, data map fields, logging/analytics events, retention jobs, backups
- Abuse rules, quotas, budgets, kill-switches
- Update/OTA/rollout/minimum-version code and release workflows
- Dependencies and lockfiles, Dockerfiles, CI workflows, build/signing config
- **Any new endpoint, screen, SDK, permission, data field or integration = new attack surface**: write the abuse cases first, add them to the map, then build.
A security-sensitive file that no map entry covers is itself a finding ("unmapped change"); fix the map, not just the code.

## 4. The loop (Claude does this automatically after each change, without being asked)
1. **Identify the change**: which files or which feature (new, modified, removed).
2. **Find affected cases**: run `python scripts/security_regression_map.py <project> --changed <files>` (or `--base <git-ref>` inside a git repo). Read the list of affected cases, plus any "unmapped security-sensitive change" warnings.
3. **New surface?** The Red Team Agent writes new abuse cases before or with the feature (test-first); QA/Test Agent adds tests; update the map, Blueprint Feature Map, `DATA_MAP.md`, `PERMISSIONS.md`.
4. **Run**: the affected cases' tests plus the baseline (add `--run`). Fix failures; never weaken or delete a test to make it pass - a changed requirement is recorded in `DECISIONS.md` first.
5. **Record** in `docs/SECURITY_REGRESSION.md`: date, change, cases run, results, anything not runnable (and why).
6. **Gate**: a failing or unrun affected case blocks Gate C/D. Only the user can accept a residual risk, and it is written in the risk register.
7. In the final message, say plainly what was re-tested and what could not be run.
Do the loop on small slices (after each feature) rather than once at the end.

## 5. Test types to build and keep
- **Authorization matrix tests**: anonymous, user A, user B, expired token, wrong role, admin - for every object endpoint.
- **Negative input tests**: injection payloads, oversize bodies, wrong types, unknown fields, path traversal, archive bombs/zip-slip, malformed files (fuzz/property tests for parsers).
- **Rate-limit and abuse-rule tests**: velocity thresholds trigger the right ladder level; quotas and budget caps hold.
- **Auth/session tests**: refresh rotation and reuse detection, revocation, logout-all, lockout, no user enumeration.
- **Webhook and payment tests**: signature verification, replay rejection, idempotency, entitlements only from verified state.
- **Config assertions**: release build not debuggable; backups off; cleartext off; security headers present; CORS not `*`; no secrets in bundles (`secret_scan.py`).
- **Permission drift test**: declared permissions == allow-list == `PERMISSIONS.md`.
- **Crypto tests**: known-answer tests, wrong-key and tampered-ciphertext rejection; key-rotation test where old tokens behave as designed.
- **Update tests**: tampered bundle rejected; downgrade rejected; kill-switch enforced server-side and in the client; minimum-version gate works.
- **Logging tests**: sample logs/analytics contain no secrets or C3/C4 data.
- **Data tests**: deletion removes/anonymises the right rows; retention job runs; export includes what it should.
- **Recovery smoke test**: restored data passes the app smoke test (scheduled, from `disaster-recovery.md`).
- **Dependency/SBOM diff**: a new dependency, SDK or licence appears in a PR summary for review.

## 6. CI integration and phone-only reality
- Path-filtered workflows run the affected cases on each pull request and block merge on failure (required status checks); a nightly job runs the entire map; a scheduled job runs the restore smoke test and the dependency scan.
- A bot comment or job summary lists "affected threat cases" so reviewers see them.
- Pre-commit (light): secret scan and lint.
- **Without CI** (chat-only sessions, phone-only workflow): Claude runs the map script and available tests itself at each slice, records the evidence, and states what the environment prevented it from running. Provide the CI workflow file in the project so the user's repository enforces the same loop.
- Keep tests fast; slow suites run nightly, but every trigger still maps to at least one fast check.

## 7. Ownership and gates
| Agent | Role in regression |
|---|---|
| Red Team Agent | Writes abuse cases and negative tests for each new surface; attacks fixes |
| QA/Test Agent | Owns the harness, the map's accuracy and CI wiring |
| Security Controller | Approves the map and any change to it; can veto when affected cases are unrun/failing |
| Quality Controller | Verifies the regression log is complete at each gate |
| Any worker agent | Posts a `CHANGE` message when touching a trigger area (see `agents.md`) |

## 8. Evidence log (`docs/SECURITY_REGRESSION.md`)
| Date | Change (files/feature) | Cases run | Result | Not run + reason | Follow-up |
|---|---|---|---|---|---|

## 9. Checklist
- [ ] Every threat case has `T-nn`, control(s), automated test or an owned `manual` entry
- [ ] `security/REGRESSION_MAP.json` valid and covers all trigger areas; no unmapped sensitive paths
- [ ] The loop was run after every feature slice and every security-sensitive change
- [ ] Failing/unrun affected cases block the gate; no test weakened to pass
- [ ] CI path-filtered + nightly full run configured (or the limitation is stated)
- [ ] `docs/SECURITY_REGRESSION.md` up to date
