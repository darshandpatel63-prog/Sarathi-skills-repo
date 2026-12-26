# BLUEPRINT.md - Whole-Project Plan (Phases 0-6, then the build map for Phase 7)

The Blueprint is the single document that thinks the entire project through, step by step, before any app code is written. It is a **living document**: Phase 0 creates the skeleton, every later phase fills its own section, Gate B freezes it, Phase 7 builds strictly from it, and every later change goes through its Change Log.

Why it exists: apps fail when the plan lives only in the builder's head. A written blueprint lets every agent see dependencies, lets the user review the whole plan on a phone, and lets later sessions continue without re-deriving anything.

## Contents
1. Rules
2. File layout
3. Template
4. How each phase feeds the Blueprint
5. Division catalogue
6. Task format and IDs
7. Scaling

## 1. Rules
- One file, `BLUEPRINT.md`, at the project root. If it passes about 400 lines, keep the index and summaries there and move division detail to `docs/blueprint/<division>.md`, linked from the index.
- Phone-friendly: short lines, `[ ]` checkboxes, tables of at most 4 columns, no giant paragraphs.
- Every task has an ID, an owner agent, a deliverable, acceptance criteria and dependencies. A task with no acceptance criteria is not a task.
- Every locked feature F1..Fn maps to divisions, components, APIs, data, permissions, threats and tests (the Feature Map).
- Nothing is built that is not in the Blueprint. Anything new is added to the Change Log first (extras still pass the Phase 3 gate).
- Write in the user's language for prose; IDs, file names and code stay in English.

## 2. File layout
```
BLUEPRINT.md                 # index + full plan (or index only if split)
docs/blueprint/              # optional division files when the plan is large
```

## 3. Template
```
# BLUEPRINT - <App name>
Version: 0.1 | Date: <today> | Status: DRAFT / FROZEN (Gate B) / BUILDING / RELEASED
Owner: Orchestrator | Mode: real sub-agents / role passes | Tier: 1 / 2 / 3

## 0. Snapshot
Purpose (1 line) | Users + region | Platforms (confirmed by the user) | Stack | Monetization | AI features? Y/N

## 1. Scope
Locked features: F1..Fn (verbatim from the user)
Approved extras: E1..En (from Phase 3)
Out of scope (explicit): ...
Assumptions: ...   Open decisions (with owner + due gate): ...

## 2. Divisions (workstreams)
D1 Product & Research | D2 Design & UX | D3 Client apps (per platform) | D4 Backend & API
D5 Data & Privacy | D6 Security | D7 Reliability (DR, release, rollback) | D8 Abuse & Fraud
D9 QA & Security Regression | D10 DevOps & Supply Chain | D11 Store/Legal/Compliance | D12 Docs & Handoff
(Delete divisions that do not apply and say why in one line.)

## 3. Phase plan  (Phase -> Sub-phase -> Tasks)
### Phase 0 Intake                   [ ] P0.1 Scope lock  [ ] P0.2 Platform confirmation  [ ] P0.3 Blueprint skeleton
### Phase 1 Study existing apps      [ ] P1.1 Pick apps  [ ] P1.2 Digests  [ ] P1.3 Per-platform expectations
### Phase 2 Feature intelligence     [ ] P2.1 Feature matrix  [ ] P2.2 Demand gaps  [ ] P2.3 UI sentiment
### Phase 3 Extras gate              [ ] P3.1 Extras list  [ ] P3.2 User decision logged
### Phase 4 UI/UX                    [ ] P4.1 Design DNA  [ ] P4.2 Distinctness Test  [ ] P4.3 Screens + platform adaptations
### Phase 5 Crew                     [ ] P5.1 Roles + mode  [ ] P5.2 Blackboard + gates
### Phase 6 Architecture + Security  [ ] P6.1 Stack + platform matrix  [ ] P6.2 Threat model  [ ] P6.3 Data map + classification
                                     [ ] P6.4 RPO/RTO + backup plan  [ ] P6.5 Key register  [ ] P6.6 Supply-chain + release/rollback plan
                                     [ ] P6.7 Abuse cases + response ladder  [ ] P6.8 Regression map  [ ] P6.9 Permissions plan  [ ] P6.10 Blueprint freeze (Gate B)
### Phase 7 Build (vertical slices)  [ ] P7.1 Foundation + auth  [ ] P7.2.. one slice per feature  [ ] P7.n Per-platform packaging
### Phase 8 Verify                   [ ] P8.1 Scans  [ ] P8.2 Checklists  [ ] P8.3 Regression + DR drill  [ ] P8.4 Distinctness re-test
### Phase 9 Handoff                  [ ] P9.1 Docs  [ ] P9.2 SECURITY_BRIEFING  [ ] P9.3 Release plan

## 4. Feature Map
| Feature | Division(s) | Components / screens | API + data | Permissions | Threat IDs | Tests |
|---|---|---|---|---|---|---|

## 5. Platform matrix
| Platform | Included? | Stack layer | Packaging + signing | Distribution | Update path | Notes |
|---|---|---|---|---|---|---|

## 6. Milestones (vertical slices)
M1 Walking skeleton (auth + one feature end to end, on every target platform) -> M2.. features -> Mn Hardening + release.
Dependency notes: which task blocks which.

## 7. Risks and decisions
Risk register (risk, likelihood, impact, mitigation, owner). Decision log pointer: DECISIONS.md.

## 8. Definition of Done
Per feature: acceptance criteria met on every target platform, security regression cases pass, permissions + data map updated, no HIGH/MEDIUM scan findings, accessibility + empty/error states done.
Per release: Gate D complete.

## 9. Change Log
| Date | Change | Reason/evidence | Requested by | Gate re-run |
|---|---|---|---|---|
```

## 4. How each phase feeds the Blueprint
| Phase | Writes into the Blueprint |
|---|---|
| 0 | Snapshot, Scope, Divisions, empty phase plan |
| 1-2 | Feature Map rows, assumptions from research |
| 3 | Approved extras E1..En |
| 4 | Screens, platform adaptations, design tasks |
| 5 | Owner agents per task, gates |
| 6 | Platform matrix, security/privacy/reliability tasks, risks, **freeze** |
| 7 | Task status, Change Log |
| 8-9 | Verification evidence, release plan |

## 5. Division catalogue (use only what the app needs)
- **D3 Client apps**: one sub-division per target platform plus shared core. Ask: what is shared, what is platform-specific?
- **D5 Data & Privacy**: data map, classification, retention/deletion, third-party register.
- **D7 Reliability**: backups, restore drills, runbook, staged rollout, rollback, kill-switch.
- **D8 Abuse & Fraud**: signals, rules, response ladder, cost guardrails.
- **D9 QA & Security Regression**: regression map, test harness, CI gates.
- **D10 DevOps & Supply Chain**: CI/CD hardening, SBOM, signing, provenance.
Add custom divisions when the product needs them (e.g. D13 Content moderation, D14 Hardware integration).

## 6. Task format and IDs
```
P7.3.2  [ ]  Order-history screen (F3)           Owner: Mobile Engineer     Depends: P7.1.4, P6.2
        Deliverable: screen + cursor-paginated API call
        Accept: loads < 1s on mid-range phone; empty/error/offline states; ownership check tested with 2 users
        Threats: T-07, T-12     Tests: tests/authz/orders.spec     Gate: C
```
IDs: `P<phase>.<sub-phase>.<task>`. Threat IDs `T-nn`, control IDs `C-nn`, features `F`, extras `E`. Keep the same IDs in the threat model, regression map and tests so everything links.

## 7. Scaling
- Tier 1 (small offline utility, no accounts): sections 0, 1, 3 (short), 4, 5, 8 - a one-screen Blueprint is enough. Still answer the seven hardening topics in one line each in the plan (privacy, recovery, supply chain, keys, updates, abuse, regression).
- Tier 2 (accounts + backend): full template.
- Tier 3 (payments, health, kids, UGC, AI, regulated data): full template plus split division files and a risk register reviewed at every gate.
