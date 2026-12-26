# Ideas, improvements & things you can generate

Offer what fits; do **not** add scope silently. Prefer "Here are 3 ideas - want me to build any?" over dumping a long wishlist.

## Contents
1. What you can generate for the user
2. Idea prompts by area
3. How to present ideas
4. Using this skill on old code vs new code

---

## 1. What you can generate (offer the relevant ones)
**Safety & quality**
- `SECURITY.md` (how to report vulnerabilities, supported versions)
- `.env.example`, `.gitignore` additions, secret-rotation checklist
- Security headers / CSP / CORS / rate-limit middleware for the user's stack
- Input-validation layer, central error handler, safe logging helper
- Regression tests for every fixed bug/vulnerability; smoke tests that launch the app
- CI workflow (GitHub Actions) running lint + tests + dependency audit + secret scan
- Crash reporting setup (Firebase Crashlytics / Sentry) and a global error boundary
- Firestore/Supabase/Storage rules rewritten with least privilege (+ rule tests)
- ProGuard/R8 keep rules, network security config, `FLAG_SECURE` on sensitive screens
- Release checklist (signing, debuggable=false, test release build, store forms)

**Documents**
- Privacy-policy and terms **drafts** (clearly marked as templates, not legal advice; name the ads/analytics SDKs actually used)
- Data-safety / privacy-label answer sheet for Play Store / App Store
- Threat model, architecture diagram, incident-response one-pager, README with run/deploy steps

**Product & growth**
- Ads (see `ads-integration.md`), subscriptions/IAP with server-side validation
- Onboarding/UX fixes, accessibility pass (contrast, labels, touch targets), localization (Gujarati/Hindi/English)
- Performance work: startup time, image sizes, lazy loading, caching, bundle size, battery use
- Offline mode, retry/back-off, better empty/error states
- Analytics (privacy-respecting), A/B ideas, feedback/rating prompts, referral loop

## 2. Idea prompts by area
- **Reliability**: What happens offline? On a slow network? With 10× the data? After an app update with old saved data?
- **Security**: Which feature would an attacker want to abuse for free value? What if the client lies about it?
- **Money**: Ads vs subscription vs one-time purchase vs freemium; where does the user feel value; where do they churn?
- **Retention**: reminders, streaks, personalization, sharing, widgets, notifications (with opt-in).
- **Trust**: visible privacy controls, delete-my-data, clear permissions, transparent errors.
- **Speed to ship**: what can be removed to launch sooner? what can be bought/bundled instead of built?
- **Quality gates**: crash-free rate target (e.g. >99.5% sessions), ANR rate, test coverage on critical paths.

## 3. How to present ideas
- Group in three buckets: **Quick wins** (under an hour), **Worth doing** (a day or two), **Big bets** (needs planning).
- For each: one line of *what*, one line of *why it matters for this app*, and the effort.
- Give a recommended top 3 and ask which to build. Keep it short unless the user asks for the full list.

## 4. Using this skill on old code vs new code
- **New project**: run the pre-coding gate, choose the security tier from `security-by-plan.md`, scaffold with secure defaults (env config, validation, auth, headers, logging, tests, CI), then write features.
- **Existing project**: read first, run the scanners and project tests to get a baseline, fix by priority, never break working behavior silently, add tests as you go, and leave the code cleaner and safer than you found it.
- **Every later change**: re-read this skill's pre-coding gate. Re-run the scanners on the changed files and mention anything new in the Guardian note.
