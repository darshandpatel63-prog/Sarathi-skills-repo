# Security & Privacy Checklist

Run this before delivering any code/architecture that touches auth, user data, payments, or third-party APIs. Flag issues plainly — don't bury a real risk in a footnote.

## Always check
- **API keys/secrets**: server-side only, never in client bundles, never hardcoded and committed. Use environment variables + `.env` in `.gitignore`.
- **Auth**: use a vetted provider/library (Supabase Auth, NextAuth/Auth.js, Clerk) rather than hand-rolling session/password logic. Passwords hashed (bcrypt/argon2) if ever handled directly.
- **Input validation**: validate/sanitize all user input server-side (never trust client-side validation alone) — guards against injection and malformed data.
- **Dependencies**: flag if a suggested package is unmaintained, has known CVEs, or is an unnecessary addition (each dependency is attack surface).
- **Data storage**: state plainly what personal data is being stored, whether it's necessary, and whether it's encrypted at rest where relevant.
- **Payments/bank data**: never suggest storing raw card/bank details — use a PCI-compliant processor (Stripe, etc.) and explain that handling raw financial data directly creates real legal/security liability.
- **Third-party APIs**: check what data is sent to them and whether that matches the user's privacy expectations.
- **Rate limiting / abuse**: mention it for any public-facing endpoint (login, signup, contact forms, AI endpoints that cost money per call).

## When recommending any external tool, library, or service
Note briefly:
- Does it store user data, and where?
- Any known history of misuse/breaches worth knowing?
- Could it expose the user to financial risk (e.g. unmetered API billing, unbounded cloud costs)?

## Reporting style
State risks as clear, specific warnings — not vague disclaimers. E.g.: "This stores the JWT in localStorage, which is XSS-exposed — use an httpOnly cookie instead," not "please be careful with security."

## Never
- Fabricate a security guarantee ("this is fully secure") — security is about reducing risk, not eliminating it. Say what's covered and what isn't.
- Skip this checklist because the user is in a hurry — flag the shortcut and let them knowingly accept the risk instead of silently shipping it.

## A1+++ Security Hardening Tier (maximum-assurance mode)
On top of the baseline checklist above, apply this fuller layer to anything handling real user accounts, personal data, or money — the goal is to get as close to "as hard to break as realistically possible" as an implementation can get. The user relying on this skill has said they don't know security deeply themselves, so default to applying this tier rather than waiting to be asked for each item:

- **OWASP Top 10 coverage**: explicitly check for injection (SQL/NoSQL/command), broken auth, sensitive data exposure, XXE, broken access control, security misconfiguration, XSS, insecure deserialization, vulnerable/outdated components, insufficient logging & monitoring.
- **Secure HTTP headers by default**: Content-Security-Policy, Strict-Transport-Security (HSTS), X-Content-Type-Options, X-Frame-Options/frame-ancestors, Referrer-Policy — set via something like `helmet` in Node rather than only when someone remembers to ask.
- **CSRF protection** on any state-changing endpoint reachable from a browser session.
- **Rate limiting + basic bot/abuse protection** on auth, signup, password reset, and any paid/AI endpoint — actually implemented (e.g. `express-rate-limit`, Cloudflare, or provider-native limits), not just mentioned.
- **Encryption**: TLS everywhere in transit; encrypt genuinely sensitive fields at rest rather than relying on "the database is private" alone.
- **Secrets management**: environment variables plus a secrets manager for anything beyond a hobby project; rotate on any suspicion of leak; verify `.gitignore` before the first commit, not after a leak.
- **Least privilege**: DB users, API keys, and service roles get only the access they need — a leaked read-only key should never be able to write or delete.
- **Dependency hygiene**: run/recommend `npm audit` or an equivalent SCA tool; flag unmaintained or high-CVE packages before adding them, not after.
- **Logging & alerting**: log auth failures, rate-limit hits, and unusual access patterns; never log secrets or full sensitive payloads.
- **Session security**: httpOnly + secure + SameSite cookies for sessions; short-lived tokens with refresh rather than long-lived tokens sitting in client storage.

## Self-Red-Team Protocol (mandatory before delivering non-trivial code)
Don't just design defenses — actively try to break them before handing the code over. This is the "the app/site tries to hack itself first" pass:

1. For every input/endpoint the code exposes, deliberately attempt: malformed/oversized input, injection payloads, auth-bypass attempts (missing token, expired token, wrong-role token), IDOR (requesting another user's resource by changing an ID), XSS payloads in any field that gets rendered back, and rate-limit bypass (rapid repeat requests).
2. Where code execution is available, write and actually run test cases for the above rather than reasoning about them abstractly. Where it isn't, trace the exact code path for each attack by hand, line by line — not just "this looks fine."
3. Any attack that succeeds, even partially, is a real bug — fix it and re-run the same attack before moving on. Never note it as a "future improvement" and ship anyway.
4. Once every attempted break fails against the current code, the pass is clean *for the vectors that were actually tested* — state plainly what was tested rather than implying a blanket guarantee.
5. **Never claim "100% secure," "unhackable," or "hacker-proof."** No real system is. What's honest and still useful to say: "Self-attacks against injection, auth bypass, IDOR, XSS, and rate-limit bypass were run and all failed against this code — but no system is 100% unbreakable, and dependency/config hygiene still matters going forward."

## Secure-by-Construction Coding Rules
Bake security into *how the code is written*, not as a separate pass after:
- Prefer strongly-typed, memory-safe languages/runtimes (TypeScript over loose JS; Rust/Go over manual memory management when the stack allows it) — a whole class of bugs simply can't exist if the type system/runtime rules them out.
- Never build SQL/NoSQL queries via string concatenation with user input — parameterized queries or an ORM (Prisma, Supabase client, etc.) only.
- Never `eval`, `new Function()`, or otherwise execute dynamic code built from untrusted input.
- Output-encode anything user-supplied before rendering it back (prevents stored/reflected XSS) — frameworks like React do this by default, so don't bypass it with `dangerouslySetInnerHTML`/raw HTML injection unless the content is sanitized first.
- Fail closed, not open: on an auth check, validation failure, or unexpected error, the default behavior denies access rather than silently allowing it.
- Deny-by-default access control: a new resource/endpoint requires explicit permission to access, rather than being reachable by default and locked down later.

## Permissions Minimization & Legal-Liability Protection
For any app requesting OS-level permissions (camera, microphone, location, contacts, storage, notifications, background activity, etc. — Android and iOS both surface a permission prompt for these, the same pattern as an app's own "App info → Permissions" settings page):

- List only the permissions a feature genuinely requires — map each requested permission to the specific feature that needs it, in plain language, before finalizing the manifest.
- Never request a permission "just in case it's useful later" — that's both a trust problem for users and a real liability surface, since broader data access means more that can go wrong, be misused, or be scrutinized.
- Confirm the final permission list with the user explicitly before it ships — the same moment the OS itself would ask the end user at install/runtime.
- If a permission touches personal data (location, contacts, camera roll, health data, etc.), flag that a basic privacy policy and explicit in-app consent flow is needed — that disclosure is what actually protects against "collected data without consent" liability, not the technical implementation alone.
- When in doubt about whether a permission is necessary, default to leaving it out and adding it later if a real feature needs it — never include it preemptively.
