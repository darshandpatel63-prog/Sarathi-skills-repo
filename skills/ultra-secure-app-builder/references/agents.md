# Multi-Agent Crew (Phase 5)

Different parts of an app need different thinking. Splitting the work into specialist agents, supervised by controller agents, catches mistakes a single pass misses - especially security and consistency.

## Contents
1. Execution modes (be honest about which one you are in)
2. Controller agents
3. Worker agents
4. Communication protocol
5. Gates and vetoes
6. Conflict resolution
7. Crew sizing
8. Optional: AI agents inside the app itself

## 1. Execution modes
- **Real sub-agents** (Claude Code, Cowork, anything with a sub-agent tool): spawn workers in parallel with a clear brief each; controllers run after workers report. Give each agent only the files and context it needs.
- **Role passes** (plain chat): one model plays each role one after another. Label each pass `[Agent: Name]`. Keep the digest short in chat; keep full output in files.
State the mode in one line when you assemble the crew.

## 2. Controller agents (they control others)
| Controller | Owns | Power |
|---|---|---|
| **Orchestrator** | Plan and `BLUEPRINT.md`, task assignment, order of work, final integration, scope (locked features F1..Fn), confirmed platforms | Assigns/reassigns tasks, breaks ties, can pause a phase |
| **Quality Controller** | Acceptance criteria for every locked feature, UX consistency with Design DNA, platform parity table, test coverage, completeness checklist, regression log completeness | Can fail a gate and send work back |
| **Security Controller** | Threat model, secrets map, security checklist, dependency choices, data classification, key register, supply-chain and release integrity, abuse rules, regression map | **Veto** - anything it blocks cannot ship until fixed |

Controllers read the whole blackboard. Workers read what they need.

## 3. Worker agents (pick what the app needs)
- **Market Research Agent** - Phase 1; produces app digests.
- **Feature Analyst** - Phase 2; builds feature matrix, demand gaps, UI sentiment.
- **UX Strategist** - flows, information architecture, onboarding, empty/error states.
- **UI Designer** - Design DNA, tokens, screens, components, Distinctness Test.
- **Motion & Interaction Designer** - signature animations, haptics, reduced-motion fallbacks, performance budget.
- **Mobile Engineer** - mobile app code, navigation, state, offline, secure storage, permission requests (`permissions-playbook.md`).
- **Desktop & Platform Engineer** - Windows/macOS/Linux and other targets: platform adapters, packaging, signing, updaters, native integrations (`platform-matrix.md`). One per platform family only when the work is large.
- **Backend Engineer** - API, business logic, jobs, webhooks.
- **Database Architect** - schema, indexes, migrations, row-level security, backups.
- **API Contract Agent** - OpenAPI/types shared by app and backend; keeps both in sync.
- **Security Engineer** - implements auth, validation, rate limits, headers, encryption, and the key lifecycle (`key-lifecycle.md`).
- **Red Team Agent** - attacks the design and code (IDOR, injection, token theft, abuse, cost-abuse); reports to Security Controller. Never attacks anything outside the user's own project. Writes abuse cases and negative tests for every new surface (`security-regression.md`).
- **Abuse & Fraud Agent** - abuse cases, signals, detection rules, response ladder, cost guardrails, `ABUSE_PLAYBOOK.md` (`abuse-fraud.md`).
- **Privacy & Compliance Agent** - data classification and `DATA_MAP.md`, third-party register, retention/deletion (`data-privacy.md`), permission audit, data minimisation, consent, privacy policy, store forms, laws (e.g. India DPDP Act, GDPR, COPPA where relevant - verify current rules).
- **Performance Agent** - startup time, bundle size, list virtualisation, image strategy, low-end device tests.
- **DevOps Agent** - Docker, CI/CD hardening, environments, secrets injection, monitoring, backups and restore drills (`disaster-recovery.md`), SBOM, signing and provenance, staged rollout, rollback and kill-switch plumbing (`supply-chain-and-updates.md`).
- **QA/Test Agent** - unit/integration/e2e plans, regression list, device and OS matrix, owner of the security regression harness and map (`security-regression.md`).
- **Docs Agent** - `BLUEPRINT.md` upkeep, README, setup for phone-based workflow, security briefing and all handoff docs.
- **Monetization Agent** (if relevant) - subscriptions/IAP rules, server-side receipt validation, pricing experiments.
- **AI Integration Agent** (if the app has AI) - see section 8.

## 4. Communication protocol
Agents talk through a shared **blackboard** file (`agents/BLACKBOARD.md`) and direct messages logged in `agents/MESSAGES.md`. Peer-to-peer is allowed (e.g. Mobile Engineer asks API Contract Agent about a field), but every message is logged so controllers can see it.

Message format:
```
[MSG-014] FROM: Mobile Engineer -> TO: API Contract Agent  (cc: Quality Controller)
TYPE: REQUEST | FINDING | CONFLICT | APPROVAL | VETO | HANDOFF | CHANGE
CONTEXT: Feature F3 - order history screen
ASK/CLAIM: Need cursor pagination on GET /orders; page size max 50
EVIDENCE: Study Report 3.2 - users complain of slow history in App X
NEEDS BY: before Gate B
STATUS: open | answered | closed
```
Blackboard sections: Locked features, Platforms, Decisions (with evidence), Open questions, Secrets map, Data map + key register pointers, Gate status, Regression status, Known risks.

Rules:
1. One owner per task; others advise, they do not edit the owner's files.
2. A message that changes an API, schema, or permission also updates the blackboard.
3. No agent may introduce a new dependency, SDK, permission, network endpoint, data field, key, update channel or platform target without telling the Security Controller.
4. Keep messages short and factual; cite evidence.
5. **CHANGE messages**: any agent touching a regression trigger area (`security-regression.md` section 3) posts a `CHANGE` message naming the files or feature; the QA/Test Agent runs the affected cases and posts the result before the work counts as done.

## 5. Gates and vetoes
- **Gate A - Plan**: Orchestrator + Quality Controller approve feature list, confirmed platforms, Design DNA, crew plan, `BLUEPRINT.md` skeleton.
- **Gate B - Architecture**: Security Controller approves threat model, secrets map, auth design, data model, `DATA_MAP.md`, RPO/RTO and backup plan, `KEY_REGISTER.md`, supply-chain and release/rollback plan, abuse plan, regression map, permissions plan. Orchestrator then **freezes** `BLUEPRINT.md`.
- **Gate C - Build**: each vertical slice reviewed by Quality + Security controllers, with the security regression loop run for that slice.
- **Gate D - Release**: secret scan clean, SBOM and dependency scan triaged, regression suite green, restore drill logged, rollback and kill-switch tested, permission audit clean, checklists complete, residual risks written down, user briefing ready.

A Security Controller VETO halts the gate. The fix, not an argument, clears it.

## 6. Conflict resolution
Typical clash: UI Designer wants heavy animation vs Performance Agent says low-end phones will lag; Product wants "login with just phone number" vs Security wants rate limits and OTP abuse controls.
1. Both agents state position + evidence in one message each.
2. Orchestrator decides within one round, preferring: security > user's locked features > performance > polish.
3. Decision is logged in `DECISIONS.md` with the reason. Max two rounds - then decide and move on.

## 7. Crew sizing
- Small utility app: Orchestrator, Quality, Security, UX/UI, Mobile, Backend, QA (7). Add a Desktop & Platform Engineer when desktop or other platforms are targeted.
- Medium app with payments/social/AI: add Database, API Contract, Privacy, DevOps, Performance, Red Team, Abuse & Fraud (14).
- Large/regulated (health, finance, kids): add Compliance depth, extra Red Team passes, Monetization.
More agents is not better - each one adds coordination cost. Add one only when it owns work nobody else would do well.

## 8. Optional: AI agents inside the app
If the *product* has AI features (chatbots, assistants, summarisers), the rules change:
- LLM/API keys live only on the server; the app calls your backend, never the model vendor directly.
- Per-user rate limits, token/cost caps and abuse detection (cost-exhaustion attacks are real).
- Treat all model input as untrusted: users, uploaded files, web pages and tool outputs can contain prompt injection. Never let model output trigger privileged actions without server-side authorization checks.
- Give tool-using agents least privilege, allow-listed tools, and human confirmation for destructive/financial actions.
- Do not send more personal data to the model than needed; log prompts without PII; tell users what is sent to a third party.
- Sanitise/escape model output before rendering or executing it.
