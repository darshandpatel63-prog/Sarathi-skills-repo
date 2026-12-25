# Ads integration & ads-related crashes

Use when the user wants ads added, ads fixed, or a crash that may come from an ad SDK. Ads must never be able to take the app down, and must follow ad-network policy (policy violations = account ban, which is worse than a crash).

## Contents
1. Before you add ads (questions + decision)
2. Android - AdMob
3. iOS - AdMob
4. Web - AdSense / ad scripts
5. Games (Unity/Godot/Flutter/React Native)
6. Policy & privacy must-dos
7. Ads that crash or freeze the app - diagnosis
8. Security of ads and rewards
9. Verify before you say "done"

---

## 1. Before you add ads
- Identify the platform, framework and ad network (AdMob is the default for apps, AdSense for websites). Do not invent ad unit IDs - the user creates them in their AdMob/AdSense account. In development use Google's **test** IDs only.
- Pick formats that fit the product: banner (low friction, low revenue), interstitial (between natural breaks, never mid-action), rewarded (user opts in for a benefit), app-open (limited, at cold start), native (blends with UI).
- Check the audience: children/teen apps need child-directed treatment; Play Families and App Store kids rules limit ad networks.
- Mention the trade-off honestly: more ads → more revenue short-term, worse retention and ratings.
- **Never hard-code an SDK version from memory.** Look up the current version from the official release notes/Maven/CocoaPods (or tell the user to use the latest) because old versions get deprecated and cause crashes.

## 2. Android - AdMob (checklist)
1. **Manifest** - the AdMob **App ID** must be present, or the app crashes at launch:
   ```xml
   <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID"
              android:value="ca-app-pub-XXXXXXXXXXXXXXXX~YYYYYYYYYY"/>
   ```
   Add `INTERNET` and `ACCESS_NETWORK_STATE` permissions if not present.
2. **Dependency** - the Google Mobile Ads SDK via Gradle (latest version from official docs).
3. **Initialize once**, early, off the main thread (Google recommends a background thread to avoid ANR), inside try/catch:
   ```kotlin
   CoroutineScope(Dispatchers.IO).launch {
       try { MobileAds.initialize(applicationContext) {} } catch (t: Throwable) { Log.e("Ads", "init failed", t) }
   }
   ```
4. **Test ads in development** - use Google's published test IDs (verify against the official "Test ads" page, they can change):
   - App ID: `ca-app-pub-3940256099942544~3347511713`
   - Banner: `ca-app-pub-3940256099942544/6300978111`
   - Interstitial: `ca-app-pub-3940256099942544/1033173712`
   - Rewarded: `ca-app-pub-3940256099942544/5224354917`
   - App open: `ca-app-pub-3940256099942544/9257395921`
   Switch to real IDs only in release builds (use `buildConfigField`/build types, never edit code by hand per build). **Never click your own live ads** - register test devices instead.
5. **Consent** - integrate Google's User Messaging Platform (UMP) for EEA/UK/other regions *before* loading ads; honour the result.
6. **Format rules**
   - Banner: attach in layout, destroy/pause/resume with the lifecycle.
   - Interstitial/rewarded: preload, show only when loaded and the Activity is alive, reload after dismissal, handle `onAdFailedToLoad` with back-off (never retry in a tight loop).
   - Never show ads on launch screens, during gameplay input, or right after an accidental-tap area; never reward before the reward callback.
7. **Release hardening** - R8/ProGuard keep rules are bundled with the SDK (don't strip them); test the **release** build with test ads.
8. **Crash safety** - ad code is optional: wrap loading/showing so a failure just means "no ad", and never block app flow on an ad callback.

## 3. iOS - AdMob
`GADApplicationIdentifier` in Info.plist, `SKAdNetworkItems` entries as listed in Google's docs, App Tracking Transparency prompt (`NSUserTrackingUsageDescription`) if using personalized ads, UMP consent, test device IDs, initialize once at launch.

## 4. Web - AdSense / ad scripts
- Site must have real, original content and required pages (privacy policy, about, contact) before approval; follow AdSense program policies.
- Put the AdSense script in `<head>`, add `ads.txt` at the site root, use responsive ad units.
- EEA/UK/other regions: use a Google-certified consent management platform (CMP) before serving personalized ads.
- Avoid layout shift: reserve fixed space (min-height) for ad slots.
- Defensive code: ad blockers and CSP can block the script - guard calls (`window.adsbygoogle = window.adsbygoogle || []`, try/catch around `push`) so the page still works. Update CSP to allow the ad domains if you use CSP.
- Never place ads on pages with prohibited content, never encourage clicks, never put ads on error/empty/under-construction pages.

## 5. Games & cross-platform
- Unity: AdMob or a mediation SDK (LevelPlay, AppLovin MAX); Flutter: `google_mobile_ads`; React Native: `react-native-google-mobile-ads`. Follow each package's native setup (App ID in `AndroidManifest.xml`/`Info.plist` is still mandatory - a very common launch crash).
- Interstitials only at natural breaks (level end), rewarded for opt-in boosts; never interrupt gameplay.
- Pause audio/game loop while a full-screen ad is displayed and resume on close.

## 6. Policy & privacy must-dos
- Privacy policy that names the ad network and data collected; accurate Play **Data safety** form / App Store **privacy labels**.
- Consent (GDPR/UMP; India DPDP; US state laws) and age-appropriate handling (COPPA - mark child-directed).
- No incentivized clicks, no deceptive placement (ads disguised as buttons/content), no ads on notification/lock-screen/launcher surfaces, no auto-clicking, no ad stacking.
- Keep ad and content distinguishable; label where required.
(This is general guidance, not legal advice - tell the user to read the current network policies.)

## 7. Ads that crash or freeze the app - diagnosis
| Symptom | Likely cause | Fix |
|---|---|---|
| Crash right at launch, log mentions Mobile Ads / `APPLICATION_ID` | App ID meta-data missing/malformed | Add correct `meta-data`, rebuild |
| ANR / freeze at start | `MobileAds.initialize` on main thread with slow work | Init on background thread |
| Crash when showing ad | Activity destroyed / ad object reused / null `Activity` | Check `isFinishing`, one-shot ad objects, null-check |
| Crash after rotation | Banner not destroyed, leaked old Activity | Lifecycle-aware `pause/resume/destroy` |
| `OutOfMemoryError` | Many AdViews/leaks, preloading too much | Reuse, destroy, limit preloads |
| Release-only crash | Shrinker/obfuscation, mediation adapters | Keep rules, matching adapter versions, test release build |
| Mediation crash | Adapter version incompatible with SDK | Align versions per the mediation compatibility table |
| Web: blank/broken page | Script blocked or errors uncaught | Guard calls, handle load failure, CSP allow-list |
| No ads showing | Wrong IDs, no fill, unapproved app/site, consent not granted | Check test ads first, then account status |

Process: reproduce (or read logs) → find the first ads-related frame in the stack → apply table → wrap SDK calls so failures degrade to "no ad" → test with test ads on debug and release builds.

## 8. Security of ads and rewards
- Rewarded-ad rewards that give real value (coins, premium) should use **server-side verification (SSV)** callbacks, otherwise they can be faked by tampering with the client.
- Do not log or expose ad unit IDs/secret reporting-API keys in client code beyond what the SDK requires; never ship AdMob/AdSense API credentials in the app.
- Ads can load third-party web content: keep WebViews that show ads separate from WebViews that hold user data or `addJavascriptInterface` bridges.
- Review which permissions and data the ad SDK adds (supply-chain check).

## 9. Verify before you say "done"
- Debug build with test ads: banner/interstitial/rewarded load, show, dismiss, and the app continues normally.
- Airplane mode, slow network, and ad-load failure: the app still works.
- Rotate the screen, background/foreground, kill and restore.
- Release build with test ads: no crash.
- State what you could **not** test (real device, real ad fill, account approval) and what the user should check in the AdMob/AdSense dashboard.
