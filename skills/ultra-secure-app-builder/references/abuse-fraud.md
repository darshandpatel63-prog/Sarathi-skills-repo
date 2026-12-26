# Abuse and Fraud Detection (Phases 6, 7, 8)

Rate limiting (see `security-checklist.md` section 5) is the floor, not the plan. Attackers spread requests across IPs, accounts and devices, so limits alone miss them. The goal here is to **detect suspicious behaviour, decide, respond, and learn** - with minimal data collection and a way for honest users to recover.

## Contents
1. Threat catalogue and signals
2. Signal sources and privacy limits
3. Detection design
4. Response ladder
5. Cost and resource guardrails
6. Scraping
7. Operations (`ABUSE_PLAYBOOK.md`)
8. Scaling and checklist

## 1. Threat catalogue and signals
| Abuse | Typical signals |
|---|---|
| **Bots and automation** | Inhuman timing, identical request sequences, headless/automation fingerprints, failed device attestation, many accounts from one device/network, no UI-driven events |
| **Scraping** | Sequential ID or page crawling, deep pagination, high read volume with no engagement, many accounts or datacentre IPs hitting the same endpoints |
| **Credential stuffing** | Many failed logins across many accounts from one IP/ASN/device, logins using breached-password patterns, bursts of password resets |
| **Account takeover** | New device + new location + sensitive action; sudden email/phone/password change; many sessions; impossible travel |
| **Fake or mass signups, multi-accounting** | Disposable email domains, VoIP/virtual number ranges, same device/payment instrument across accounts, promo/referral loops |
| **Spam, fake reviews, harmful UGC** | Link/keyword bursts, new accounts posting at volume, duplicate content, reports from users |
| **Resource and cost abuse** | Heavy AI/SMS/email/storage/bandwidth/compute use per account, SMS pumping (traffic to unusual or premium-rate countries), large uploads, long-running jobs, free-tier farming |
| **Payment abuse** | Card testing (many small attempts), many failed charges, stolen-card patterns, chargebacks, refund abuse, replayed receipts/webhooks, subscription sharing, coupon/referral abuse |
| **API probing** | Spikes in 401/403/404, ID enumeration, parameter fuzzing, requests for admin paths |
Pick the rows that apply to the app's features and money flows; write each as an abuse case with an ID (`T-nn`) in the threat model so it enters the regression map.

## 2. Signal sources and privacy limits
- **Server events**: auth, signup, purchases, content, API calls, errors - the richest, cheapest source. Log structured events: actor, action, resource, result, time, coarse network info (IP/ASN), device/installation ID, cost units.
- **Device/app attestation** (Play Integrity, App Attest/DeviceCheck) as a *signal* for high-risk actions; the decision stays on the server. Desktop equivalents are weaker - lean on behaviour and account signals.
- **Behaviour**: velocity (events per minute/hour/day per account, device, IP, payment instrument), diversity (many accounts per device), sequence anomalies.
- **Reputation**: datacentre/VPN/proxy ranges, disposable-email lists, phone-number type, breached-password checks.
- **Payment provider risk tools** (e.g. Stripe Radar-style features or the gateway's fraud settings) before building your own.
- **Challenges** as step-up: OTP, attestation, proof-of-work, CAPTCHA (use sparingly; they hurt accessibility and conversion).
Privacy limits (apply `data-privacy.md`): collect only signals you will use; avoid invasive fingerprinting; list every signal in `DATA_MAP.md`; keep identifiers pseudonymous in logs; set short retention; explain fraud-prevention data use in the privacy policy; do not use sensitive categories as signals.

## 3. Detection design
1. **Start with simple, explainable rules** (thresholds and velocities) on counters in the existing database/cache and structured logs. No new dependency is needed to begin.
2. **Combine rules into a risk score** (for example 0-100) per action, with named reasons, e.g. +30 new device, +25 datacentre IP, +40 velocity breach. Different actions have different thresholds (login < payout).
3. **Shadow mode first**: log the decision without enforcing it, review false positives for a period, then enforce. Keep a rule changelog.
4. **Allow-lists and exceptions** for support staff, tests, partners.
5. **Measure**: detection rate, false-positive rate, appeals, time to respond, cost saved. Tune rules from data.
6. Use machine learning only when there is enough labelled data and the rule system has plateaued; keep a human-readable fallback.
7. Server-side enforcement only: client checks are hints. Never reveal exact thresholds or reasons in error messages.
8. Rules are code: unit-tested, versioned, covered by the regression map (a rule change is a trigger).

## 4. Response ladder (define per abuse type before launch)
| Level | Action | Examples |
|---|---|---|
| 0 Observe | Log, tag, alert | New pattern under shadow mode |
| 1 Friction | Step-up challenge, email/OTP verification, short delay | New device doing a sensitive action |
| 2 Throttle | Lower limits, tarpit, queue | Suspected scraper or bot |
| 3 Restrict | Disable high-risk features; hold payouts, withdrawals, purchases, referrals for review | Promo abuse, card-testing suspect |
| 4 Suspend | Temporary account/device suspension; revoke sessions, refresh tokens, API keys | Account takeover, active attack |
| 5 Ban / legal | Permanent block, chargeback handling, report to the provider/authorities where appropriate | Confirmed fraud |
Payments specifics: require 3-D Secure/step-up where the gateway supports it, cap attempts per card/device/account, hold first high-value transactions for review, reconcile refunds, never grant entitlements before a verified server-side payment state.
Fairness: every restriction has a human review path and a clear, non-revealing message ("We couldn't complete this. Contact support with code X"). Automated decisions with serious effects get human review. Log every action (who/what/why) in an audit trail.

## 5. Cost and resource guardrails
- **Per-user and global budgets** for the expensive resources: AI tokens, SMS/email sends, storage, bandwidth, compute minutes, third-party API calls.
- **Hard caps with circuit breakers**: when a budget is hit, disable the costliest feature (kill-switch, `supply-chain-and-updates.md` section 10) and alert a human; never let a bot run up an unbounded bill.
- Alerts at 50/80/100% of daily and monthly budgets; billing alarms on the cloud account.
- SMS: country allow-list, per-number and per-account caps, cooldowns, detection of sudden traffic to unusual destinations.
- AI features: max input/output size, concurrency limits, per-user quotas, abuse filtering, no unauthenticated access.
- Uploads: size and count limits, storage quotas, signed URLs with short expiry, background scanning where risk warrants.

## 6. Scraping
You cannot make scraping impossible; you can make it costly and detectable: require auth for valuable data, opaque IDs, pagination caps, response shaping (return only needed fields), per-account and per-network read quotas, behavioural anomaly rules, optional canary/watermark records for leak tracing, terms of service. Decide what data is actually worth protecting and put the strongest controls there.

## 7. Operations (`ABUSE_PLAYBOOK.md`, Tier 2 and 3)
- A dashboard and alerts for the key signals; a weekly review of rule performance and new patterns.
- One playbook entry per abuse type: how to confirm, how to respond, who decides, how to undo a false positive, customer messaging.
- Incident link: serious abuse becomes an incident handled with `RECOVERY_RUNBOOK.md`.
- Feedback loop: every confirmed incident adds or tightens a rule, a threat-model case and a regression test (`security-regression.md`).

## 8. Scaling and checklist
- **Tier 1**: rate limits, input caps, quotas, structured logging, no unauthenticated expensive endpoints.
- **Tier 2**: velocity rules, step-up verification, shadow mode, per-user budgets, cost alerts, kill-switches.
- **Tier 3**: risk scoring, payment-risk tooling, review queue, attestation signals, dedicated playbooks, regular rule reviews.
Checklist:
- [ ] Abuse cases written for every money, cost, content and data-value flow (with `T-nn` IDs)
- [ ] Signals chosen, minimal, documented in `DATA_MAP.md`
- [ ] Rules + risk score in shadow mode, then enforced; false-positive handling exists
- [ ] Response ladder defined per abuse type, with appeal path and audit log
- [ ] Per-user and global budgets, hard caps, billing alerts, SMS/AI/upload guardrails
- [ ] Payment abuse controls and server-side entitlement rules
- [ ] Playbook, dashboard and review cadence (Tier 2-3)
- [ ] Rules covered by regression tests
