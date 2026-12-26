# Research Playbook (Phases 1-3)

Goal: make every feature and UI decision traceable to evidence about real apps and real users.

## Contents
1. Choosing which apps to study
2. Where to look
3. Per-app digest template
4. Feature matrix (the core artifact)
5. Finding demand gaps
6. Reading UI sentiment
7. Evidence quality rules
8. Study Report layout

## 1. Choosing which apps to study
Pick 5-8, covering different tiers - each tier teaches something different:
- **Leader** (most downloads): what the market considers table stakes.
- **Challenger** (fast-growing): what it does differently to win share.
- **Niche specialist**: depth in one workflow.
- **Regional/local player** for the user's target country: local payments, languages, habits (e.g. UPI, regional languages, low-end Android devices in India).
- **Loved indie**: small apps with fanatical reviews - usually the best UX ideas.
- **Adjacent-category app**: borrows ideas from outside the category.
- **Per platform**: when several platforms are targeted, study the leading app on each (a Windows, macOS or Linux user expects different shortcuts, menus, window handling, installers and updates than a phone user).

If the user named reference apps ("like X"), include them, but still add at least two they did not name.

## 2. Where to look (use whatever tools exist)
- Play Store / App Store listings: rating, review count, "what's new", screenshots, data-safety/privacy labels, in-app purchase list.
- Review sorting: read the *most recent*, the *1-2 star*, and the *4-5 star* reviews separately. Recent reviews reflect the current version.
- Reddit, X, YouTube reviews, Product Hunt, Trustpilot, G2/Capterra (business apps), Hacker News, regional forums.
- Release notes/changelog history: shows what users asked for and what the team shipped.
- Official help-centre/FAQ: reveals where users get confused.
- UI galleries and the apps' own marketing screens for visual patterns (look, never copy).

Search tips: query "<app> reviews complaints", "<app> missing feature", "<app> alternative", "best <category> app <current year>", "<app> redesign feedback". Use the actual current date/year in queries. Fetch pages for detail instead of trusting snippets.

## 3. Per-app digest template
```
App: <name> | Tier: <leader/...> | Rating: <x.x (n reviews)> | Model: <free/ads/sub/IAP>
Platforms offered + per-platform differences (feature gaps, shortcuts, sync):
Core flow (3-6 steps):
Onboarding (screens, permission asks, sign-up friction):
Signature UI traits (layout, colour mood, navigation, motion):
Praised for (top 3-5):
Complained about (top 3-5):
Most-requested missing features:
Security/privacy signals (login type, data collected, permissions requested, trackers/SDKs, breaches in news):
Takeaway for our app:
```

## 4. Feature matrix (the core artifact)
One row per feature - first every locked feature F1..Fn from the user, then any extra candidates.

| Feature | Exists in (apps) | How it works there | What users praise | What users complain about | Decision | Our improvement |
|---|---|---|---|---|---|---|

Decision values: **BUILD** (user-locked or clearly needed), **BUILD+IMPROVE** (exists but users are unhappy), **EXTRA-PROPOSE** (goes to the Phase 3 gate), **SKIP** (low demand/high risk - say why).

For each locked feature that exists elsewhere, you must fill "complain about" - that column is where the improvement comes from. If nobody complains, say "no consistent complaints found".

## 5. Finding demand gaps
A demand gap = users ask for it repeatedly, few apps deliver it.
1. Collect "I wish", "why can't", "please add", "missing" phrases across the studied apps' reviews/forums.
2. Cluster into themes; count how many apps and how many separate users mention each (rough counts are fine; say "approx").
3. Rank by (frequency x pain) / effort.
4. Top gaps become extras proposals, each with evidence.

Also check *quiet* demands: features that are common in the category but poorly executed (slow search, forced sign-up, ad overload, no offline mode, no dark mode, no data export, no account deletion).

## 6. Reading UI sentiment
Record which UI qualities earn praise vs. complaints: "clean", "fast", "cluttered", "confusing navigation", "too many popups", "tiny buttons", "eye-friendly dark mode", "smooth animations", "laggy". Look for rating swings after redesigns - they show what users punish. Convert each into a rule for our Design DNA, e.g. "No modal popups before first value", "primary action reachable by thumb".

Also note device reality: low-end phones, small screens, slow networks. If many reviews say "laggy", premium animation must degrade gracefully.

## 7. Evidence quality rules
- Tag each claim: **[V]** verified in a fetched source this session, **[K]** general knowledge, unverified.
- Never fabricate numbers. If you cannot get a rating or install count, write "not retrieved".
- Do not quote reviews at length; paraphrase themes. Short attributions are fine.
- A single angry review is an anecdote; a theme across many reviews is evidence.
- Note the review date range; old complaints may already be fixed.
- Watch for fake/paid review patterns and SEO listicles; prefer first-party and user-generated sources.

## 8. Study Report layout (`STUDY_REPORT.md`)
1. Scope + apps chosen (why)
2. App digests
3. Feature matrix
4. Demand gaps (ranked)
5. UI sentiment rules
6. Security/privacy lessons from competitors (breaches, over-collection)
7. Extras candidates -> feed Phase 3
8. Evidence log (links, dates, [V]/[K] tags)
