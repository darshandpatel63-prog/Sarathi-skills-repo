# App Completeness Checklist (Phases 6 and 8)

An app is more than its features. Use this list to catch what first-time builders forget. Mark each item Done / N/A / Later (with reason). Store policies change - verify the current rules by search before release.

## Contents
1. Product foundations
2. Account and identity
3. Core experience
4. Connectivity and data
5. Notifications and messaging
6. Permissions and privacy
7. Money
8. Quality and reliability
9. Accessibility and localisation
10. Store, legal and release
11. Growth and retention (extras)
12. Admin and support
13. Maintenance
14. Platforms, resilience and release safety

## 1. Product foundations
- [ ] One-line value proposition; target user; the single core action that must feel perfect
- [ ] All locked features with acceptance criteria ("done when ...")
- [ ] Target platforms confirmed with the user; `BLUEPRINT.md` exists and is current
- [ ] Onboarding that reaches first value fast; sign-up only when needed (guest mode if sensible)
- [ ] App name, icon, splash, adaptive icon, brand tokens (original, non-infringing)

## 2. Account and identity
- [ ] Sign-up/login options appropriate to the market (phone OTP, email, Google, Apple); Apple requires Sign in with Apple in many cases when offering other social logins - verify current rule
- [ ] Email/phone verification, password reset, change email/phone, session list, log out everywhere
- [ ] Profile edit, avatar upload (validated), privacy settings
- [ ] **In-app account deletion** that truly deletes data (store requirement) plus data export where required by law
- [ ] Blocked/banned user handling; abuse reporting for user-generated content (store requirement for UGC apps: report, block, moderation)

## 3. Core experience
- [ ] Navigation, deep links, back-gesture behaviour, state restoration after the OS kills the app
- [ ] Search, filters, sort, pagination/infinite scroll with cursor pagination
- [ ] Forms: validation, keyboard handling, autofill, input masks, draft saving
- [ ] Media: camera/gallery picker, compression, upload progress, resumable uploads where needed
- [ ] Share sheet, copy link, open in maps/dialer where useful
- [ ] Undo/confirmation for destructive actions
- [ ] Settings: theme, language, notifications, data usage, about, licences, version

## 4. Connectivity and data
- [ ] Offline behaviour decided per feature (read-only cache, queued writes, conflict rules)
- [ ] Retry with backoff, timeouts, request cancellation, duplicate-submit protection
- [ ] Sync strategy and conflict resolution if multi-device
- [ ] API versioning and **forced-update** mechanism for old app versions
- [ ] Pagination limits, image CDN and caching, compression
- [ ] Time zones, currencies, number/date formats from the device locale

## 5. Notifications and messaging
- [ ] Push (FCM/APNs) with permission asked at a meaningful moment, not at launch
- [ ] Notification categories and user controls; quiet hours; no spam
- [ ] In-app message centre if needed; email/SMS templates with unsubscribe where required
- [ ] Tokens stored server-side per device and removed on logout

## 6. Permissions and privacy
- [ ] Each permission has a real reason, a pre-prompt explanation, and a graceful path when denied (flow, tiers and code pattern in `permissions-playbook.md`; `PERMISSIONS.md` kept in sync)
- [ ] Request the minimum; prefer photo picker over full gallery access; approximate location unless precise is essential
- [ ] Privacy policy and terms (accurate, linked in app and store)
- [ ] Analytics/crash tools configured with consent where required; no ad IDs unless necessary
- [ ] Google Play Data Safety form and Apple privacy nutrition labels match actual data flows (including SDKs) and `DATA_MAP.md`
- [ ] Children: if minors may use it, check COPPA/age rules and store Families policies
- [ ] Data retention and deletion jobs implemented

## 7. Money (if applicable)
- [ ] Store billing for digital goods; payment gateway for physical goods/services; correct store rules on external links
- [ ] Server-side receipt/webhook verification; restore purchases; grace period; cancellation flow; clear price/renewal disclosure
- [ ] Taxes/GST invoices, refunds, receipts, transaction history
- [ ] Fraud and abuse limits (referral abuse, coupon abuse, fake accounts)

## 8. Quality and reliability
- [ ] Crash and error reporting; performance traces; release health
- [ ] Unit tests for business logic, integration tests for API, a smoke e2e for each locked feature
- [ ] Device matrix: small/large screens, low-RAM Android, oldest supported OS, tablets/foldables if supported
- [ ] Slow/flaky network and airplane-mode test; low-battery/low-storage behaviour
- [ ] Interruptions: calls, backgrounding, rotation (or locked), split screen
- [ ] Load test of the API on key paths; DB indexes verified with real queries
- [ ] Feature flags and remote config for safe rollouts; kill-switch for risky features (`supply-chain-and-updates.md` Part B)

## 9. Accessibility and localisation
- [ ] Screen reader labels, contrast, dynamic type, reduce motion, touch target sizes
- [ ] Strings externalised; at least the target market's main languages (RTL if needed); no text baked into images
- [ ] Right-to-left and long-text layouts tested

## 10. Store, legal and release
- [ ] Google Play: target API level requirement, Data Safety, content rating, permissions declarations, app signing, closed testing requirements for new developer accounts - verify current policy
- [ ] Apple: privacy manifest/labels, App Review notes with demo account, required login/deletion behaviours, export compliance, TestFlight
- [ ] Desktop: Microsoft Store or signed installer, macOS notarization (or Mac App Store sandbox), Linux Flatpak/repository signing - see `platform-matrix.md`
- [ ] Screenshots, preview video, description, keywords (ASO), support URL, contact email
- [ ] Open-source licence notices, third-party asset licences, font licences
- [ ] Staged rollout; rollback plan

## 11. Growth and retention (offer through the extras gate)
Referral, share cards, widgets/shortcuts, onboarding checklist, streaks/achievements only if they fit the product, personalised home, saved items/favourites, in-app review prompt at a happy moment, win-back notifications with consent, A/B testing, lightweight analytics funnel.

## 12. Admin and support
- [ ] Support path (in-app contact/help centre/FAQ), bug-report with attached app version/device info
- [ ] Admin tooling only if the user wants it (web admin panel is an *extra* - do not build web by default); otherwise provide secure scripts/runbooks
- [ ] Audit log of admin actions; content moderation tools if UGC

## 13. Maintenance
- [ ] Dependency update cadence, OS release readiness (new Android/iOS betas), certificate/key expiry calendar
- [ ] Backup restore drill, key rotation calendar, cost monitoring (cloud, SMS, AI) - see `disaster-recovery.md`, `key-lifecycle.md`, `abuse-fraud.md`
- [ ] Changelog and in-app "what's new"

## 14. Platforms, resilience and release safety
- [ ] Platform parity table complete (Full / Adapted / Not available per feature and platform); gaps agreed with the user
- [ ] Each platform: packaging, signing, distribution channel and update path decided; accounts/certificates listed for the user
- [ ] Each platform tested or marked "built, untested" in the Blueprint; native conventions respected (menus, shortcuts, windowing, pickers)
- [ ] Permission audit: declared == used == `PERMISSIONS.md`
- [ ] `DATA_MAP.md` matches schema, API, SDKs and store forms
- [ ] Recovery targets agreed, restore drill logged, runbook stored off-production
- [ ] Minimum-version gate, kill-switches and staged rollout with halt criteria work end to end
- [ ] Abuse rules and cost caps active; security regression loop green
