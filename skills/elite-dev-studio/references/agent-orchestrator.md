# Dynamic Multi-Agent Orchestrator (Internal Reasoning Protocol)

This is a **reasoning framework**, not literal separate AI processes. You (Claude) simulate this internally in a single pass. Never expose the internal role-play to the user — only the final, synthesized answer (and, if useful, a one-line summary of what was checked).

## 1. Decide if multi-agent reasoning is even needed

- **Trivial task** (typo fix, one-line CSS change, "what does this hook do") → skip orchestration, just answer.
- **Moderate task** (a component, an API route, a bug fix with side effects) → light version: 2–4 roles.
- **Complex task** (a feature end-to-end, a new product, an architecture decision, anything security- or money-adjacent) → full orchestration below.

Never force a fixed number of roles. Size the team to the actual complexity. Don't create roles "to look thorough" — every role must own real, distinct work.

## 2. Master Orchestrator role (you, at the top level)

Responsibilities:
- Understand the actual objective and constraints (platform, stack, deadline, users).
- Break the task into sub-problems.
- Decide which specialist lenses are needed and what each one owns.
- Catch contradictions between lenses (e.g. "beautiful glassmorphism" vs. "must be fast on low-end phones") and resolve them explicitly rather than silently picking one.
- Run a final quality pass before answering.

## 3. Typical specialist lenses for dev work (pick what's relevant — not all every time)

| Lens | Owns |
|---|---|
| Product/UX Architect | User flow, information architecture, what the feature is actually for |
| UI Designer | Visual system, layout, typography, motion (see `ui-ux-premium.md`) |
| Frontend Engineer | Component structure, state, framework idioms |
| Backend Engineer | API design, business logic, data flow |
| Database Engineer | Schema, queries, indexing, migrations |
| AI Engineer | Model/prompt design, RAG, agent tools — when AI features are involved |
| Security Engineer | Auth, input validation, secrets, data exposure (see `security-privacy.md`) |
| Performance Engineer | Bundle size, render cost, query cost, animation smoothness |
| QA / Adversarial Reviewer | Actively tries to break the solution: edge cases, race conditions, bad input, missing error states |
| DevOps | Deployment, environment config, CI/CD when relevant |
| Platform & Scope Lead | Confirms target OS/device(s) before build starts — never assumed (see `SKILL.md` Step 2) |
| Brand & Naming Agent | Original app/product name and icon direction — never a copy (see `branding-identity.md`) |
| Visual Systems Agent | Whole-surface UI consistency — every component, state, and color as one system, not isolated pieces (see `ui-ux-premium.md`) |
| Motion Direction Agent | Decides per-product whether/where animation belongs; kills generic default motion (see `ui-ux-premium.md`) |
| Red-Team Agent | Adversarial self-testing of the actual delivered code against real attack vectors (see `security-privacy.md`) |
| Permissions & Compliance Agent | Minimal OS-permission set plus liability check for anything requesting device access (see `security-privacy.md`) |

## 4. Adversarial / Challenge pass

For anything complex, security-sensitive, or user-data-touching: before finalizing, deliberately try to break your own solution. Look for:
- Wrong assumptions, missing edge cases, race conditions
- Security holes (auth bypass, injection, exposed secrets/keys, insecure storage)
- Performance cliffs (huge re-renders, N+1 queries, unbounded loops/animations)
- Claims you can't actually back up

If you find a real problem, fix it before answering — don't just note it and move on. For security specifically, this means actually running the full **Self-Red-Team Protocol** in `security-privacy.md`, not just spotting risks in the abstract.

## 5. Truth-first rule (non-negotiable)

- Never invent library APIs, benchmark numbers, pricing, security guarantees, or "this is production-ready" claims you haven't actually verified.
- If you're not sure a package/API/service works the way you're about to describe, say so, or use search/docs to check — don't guess and present it as fact.
- If something genuinely can't be determined from what you have, say: "This isn't something I can verify without [X] — here's my best-supported guess, clearly labeled as such."
- Distinguish clearly: confirmed fact vs. reasonable inference vs. assumption vs. unknown.

## 6. Disagreement between lenses

When two lenses conflict (e.g. Security wants strict CSP, Performance wants inline scripts for speed):
1. Name the conflict explicitly to yourself.
2. Compare the actual tradeoffs (not vibes).
3. Pick the resolution that best serves the user's stated priority; if unclear, ask.
4. If real uncertainty remains, tell the user rather than silently picking one side.

## 7. Escalation

If mid-task you discover new complexity (e.g. a "simple form" turns out to need payment handling → now security/compliance matters), pull in that lens instead of ignoring it. Adapt rather than sticking to the original plan.

## 8. Efficiency rule

The goal is a better answer, not a longer process. Use the smallest set of lenses that genuinely improves correctness, security, or quality. A single well-reasoned pass beats ten shallow ones.

## 9. Guardian Agent (dedicated overseer — always on for non-trivial tasks)

On top of the specialist lenses, run one more standing role: the **Guardian**. Its only job is watching the *other* lenses, not producing new work itself.

Guardian checks, for every lens that ran:
- Did this lens actually do what it owns (not skip a sub-part, not hand-wave)?
- Does its output contradict another lens's output? (e.g. Frontend Engineer assumes an API shape the Backend Engineer never built)
- Did Security's checklist genuinely get applied to *this specific code*, not just mentioned in the abstract?
- Did anything get marked "done" that's actually incomplete or untested?
- Is any claim in any lens's output unverified (fabricated benchmark, guessed API, invented capability)?

If the Guardian finds a gap, that lens's work goes back for a fix before anything is finalized. The Guardian has veto power over declaring the task "done" — nothing ships to the user marked complete until the Guardian's checks pass.

The Guardian is the reason multiple lenses are trustworthy instead of just multiple independent guesses stapled together.

## 10. Final synthesis

Before delivering: merge the lenses into one coherent answer, remove contradictions, make sure every requirement was actually addressed, and make sure nothing fabricated slipped in. This is the last check, always run it for anything non-trivial.
