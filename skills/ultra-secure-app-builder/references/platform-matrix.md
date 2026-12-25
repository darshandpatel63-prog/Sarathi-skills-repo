# Platform Support and Stack Selection (Phases 0, 6, 7)

Goal: build for every system the user wants - Android, iOS, Windows, macOS, Linux and others - from as little duplicated code as is sensible, using safe, modern, actively maintained languages. Platform support changes quickly: before fixing the stack, verify current status and latest stable versions with search, and say if you could not verify.

## Contents
1. The platform question
2. Stack selection
3. Language and framework rules (safe, modern, low-bug)
4. Shared-core architecture
5. Per-platform specifics
6. Other targets
7. CI build matrix and what a phone can and cannot do
8. Platform parity table
9. Desktop-specific threats

## 1. The platform question
- **User named platforms** -> build for exactly those, together, from one codebase when practical. Do not narrow the list silently; if one platform cannot share code, say so and size the extra work.
- **User did not name platforms** -> ask before anything else. One question, tappable if a choice tool exists: `Mobile (Android + iOS)` / `Desktop (Windows + macOS + Linux)` / `All five` / `Other - I'll tell you`. Do not guess and do not default to Android.
- "Other" can include Apple Watch/TV/Vision, Wear OS, Android TV, ChromeOS, HarmonyOS, handheld Linux devices, Raspberry Pi - see section 6.
- Web is **not** a platform here: never add a web build unless the user asks for it (even if the chosen framework could emit one).
- Record the answer in `BLUEPRINT.md` (Snapshot + Platform matrix). Adding a platform later is a Blueprint change.

## 2. Stack selection
Choose by the *set* of platforms, then by feature needs (deep OS integration, hardware, performance, team skills).

| Targets | Primary choice | Alternative | Why / caveat |
|---|---|---|---|
| Android + iOS | React Native with Expo + strict TypeScript, or Flutter | Kotlin Multiplatform + Compose Multiplatform | Largest ecosystems; Expo gives cloud builds and signed OTA updates |
| Android + iOS + Windows + macOS + Linux (all five) | **Flutter (Dart)** - one codebase, desktop targets are on the stable channel | Kotlin Multiplatform + Compose Multiplatform (desktop via JVM) | React Native lacks an official Linux target; check current iOS/desktop maturity of any alternative |
| Mobile + Windows/macOS only | React Native + react-native-windows / react-native-macos, or Flutter | Flutter | Verify the desktop forks are current |
| Desktop only | Tauri 2 (Rust core + typed UI) or Flutter desktop | Native (WinUI/.NET on Windows, SwiftUI on macOS); Electron only if a hardened config is accepted | Smaller attack surface than Electron when capabilities are minimal |
| Apple family only | Swift + SwiftUI | - | iOS, iPadOS, macOS, watchOS, tvOS, visionOS from shared Swift |
| Windows only | C#/.NET with WinUI 3 | Tauri, Flutter | Best OS integration |
| Linux only | Flutter, Tauri, or GTK/Qt | - | Package as Flatpak first |

Rules:
- Prefer the option with the least platform-specific code that still meets the locked features. Hardware, background work, system integration and licence-restricted codecs are the usual reasons to drop to native code behind an interface.
- Re-check the table with search - frameworks gain and lose platforms. Cite what you verified in `DECISIONS.md`.
- Explain the choice in one line per platform ("why this, what it costs").

## 3. Language and framework rules (safe, modern, low-bug)
No stack is bug-free, so never promise it. The goal is the lowest practical bug and vulnerability rate:
1. **Memory-safe, statically typed languages**: TypeScript (strict), Dart (sound null safety), Kotlin, Swift, Rust, Go, C#/.NET, Java. Python only with type hints and a validator (FastAPI + Pydantic). Avoid C/C++ unless a feature truly needs it; if so, isolate it, fuzz it, and note it in the threat model.
2. **Latest stable or LTS** versions of runtimes, frameworks and packages, verified by search at build time - never from memory. Pin exact versions via lockfiles; schedule updates.
3. **Strict tooling on from day one, warnings as errors**: TS `strict` + ESLint with security rules; Dart analyzer with strict lints; Kotlin warnings-as-errors and detekt; Swift strict concurrency; Rust `clippy` (and `forbid(unsafe_code)` where possible).
4. **Tests as the bug net**: unit tests for logic, integration tests for API/DB, property-based or fuzz tests for parsers and validators (archives, images, documents, URLs), plus the security regression suite (`security-regression.md`).
5. **Static analysis in CI**: dependency audit, SAST (e.g. CodeQL or Semgrep), secret scan, licence check.
6. Do not adopt deprecated frameworks, abandoned packages (no release for a long time, unresolved critical issues), or exotic languages the user cannot maintain.
7. Backend default: TypeScript (NestJS/Express), Go or Kotlin; FastAPI if the user prefers Python. PostgreSQL by default.

## 4. Shared-core architecture
- **Shared core** (business logic, validation, API client, state, crypto helpers) -> one codebase.
- **Platform adapters** behind interfaces: `SecureStorage`, `PermissionService`, `FilePicker/FileSaver`, `Notifier`, `Updater`, `Biometrics`, `DeepLinks`. Each platform implements the interface; the core never calls OS APIs directly. This keeps platform differences testable and contained.
- **Adaptive UI**: one Design DNA, platform-appropriate patterns (navigation, menus, shortcuts, window behaviour) - see `ui-design-system.md` section on platforms.
- Feature flags per platform for features that cannot ship everywhere on day one.

## 5. Per-platform specifics
| Platform | Secure storage | Packaging and signing | Distribution | Updates |
|---|---|---|---|---|
| **Android** | Keystore (hardware-backed where available) | AAB with Play App Signing; protect the upload key | Google Play (also direct APK - warn about sideload risk) | Store; staged rollout; in-app update API; OTA only for allowed layers |
| **iOS / iPadOS** | Keychain (`...ThisDeviceOnly` for sensitive) | Apple provisioning, App Store Connect | App Store, TestFlight | Store; phased release; OTA only for allowed layers |
| **macOS** | Keychain | Developer ID signing + hardened runtime + notarization; App Sandbox + entitlements for the Mac App Store | Mac App Store, or notarized DMG/PKG | Store, or a signed updater with mandatory signature verification |
| **Windows** | Credential Manager / DPAPI (via a maintained secure-storage library) | Authenticode signing or MSIX signing (certificate or managed signing service) | Microsoft Store, or signed installer / winget | Store/MSIX, or a signed updater; do not require admin rights to run |
| **Linux** | Secret Service (libsecret: GNOME Keyring/KWallet); handle "no keyring available" without silent plaintext fallback | Flatpak (preferred sandbox), Snap, deb/rpm with signed repository, AppImage with published checksums/signature | Flathub, distro/own repository, Snap Store | Repository/Flatpak updates; never an unsigned self-updater |

Notes:
- Each platform has different permission and sandbox models - see `permissions-playbook.md`.
- Native conventions matter: macOS menu bar and Cmd shortcuts; Windows title bar, snap layouts, high-DPI; Linux follows the desktop environment and uses portals; all desktop targets need keyboard navigation, resizable windows, drag and drop where it helps, multi-monitor/high-DPI.
- Platform-specific signing certificates, accounts and fees are the user's responsibility; list them up front in the Blueprint.
- Verify current store/signing requirements by search before release.

## 6. Other targets
| Target | Reality check |
|---|---|
| Android TV / Google TV, Wear OS, Android Auto | Separate UI/form factor and store rules; shared core possible, UI is separate; Auto has restricted app categories |
| watchOS, tvOS, visionOS | Swift/SwiftUI native; shared logic via Swift packages or KMP |
| ChromeOS | Runs the Android app or Linux container; test on a Chromebook profile |
| HarmonyOS / OpenHarmony | Separate toolchain (ArkTS/ArkUI); check whether the chosen framework has a maintained port - if not, say it needs separate work |
| Steam Deck, Raspberry Pi, handhelds | Linux (Flatpak, ARM64 for Pi); test controller/touch input |
| Car, TV boxes, smart displays, game consoles | Often closed SDKs and approval programs - state plainly if reach is not realistic |
Never claim support you have not checked. If a platform needs a different stack, give the cost and let the user decide (this is a Blueprint decision, not an "extra" to slip in).

## 7. CI build matrix and what a phone can and cannot do
- The user codes from a phone, so **all builds happen in cloud CI**: Linux runner (Android, Linux packages, backend), Windows runner (Windows installer/MSIX), macOS runner (iOS and macOS - Apple toolchains require macOS). Produce signed artifacts per platform with hashes.
- Be honest about testing: a phone cannot run Windows/macOS/Linux builds. Ask who can test each OS (friend, spare PC, cloud VM/device farm). Without testing on a platform, mark it "built, untested" in the Blueprint.
- iOS/macOS distribution requires an Apple Developer account; Windows signing needs a certificate or signing service; Play requires its developer account and testing track for new accounts - verify current rules.

## 8. Platform parity table (put in the Blueprint)
| Feature | Android | iOS | Windows | macOS | Linux | Notes |
|---|---|---|---|---|---|---|
Mark each cell: Full / Adapted (how) / Not available (why). Locked features that cannot be Full on a requested platform go back to the user with options.

## 9. Desktop-specific threats (add to the threat model when desktop is targeted)
- Local attackers and other users on the same machine: file permissions on app data, temp files, crash dumps and logs; no secrets on disk in plaintext.
- IPC and local servers: avoid listening sockets; if needed bind to loopback with a per-session random token, validate the origin; protect named pipes/Unix sockets with permissions.
- Custom URL scheme/deep link handlers: validate every parameter; never run commands from them.
- DLL/library search-order hijacking and unsigned plugins: load only from the install directory, sign binaries, no user-writable load paths.
- Installers and updaters: run unprivileged where possible; updater verifies signature and version monotonicity before applying (`supply-chain-and-updates.md` Part B); no update over plain HTTP.
- Embedded web views (Electron/Tauri/WebView2): context isolation, no Node integration in renderers, sandbox on, strict Content-Security-Policy, no remote content in privileged contexts, navigation and new-window allow-lists, minimal capability/permission configuration, validate every IPC message.
- Untrusted files the app opens (archives, images, documents): path traversal ("zip-slip"), decompression bombs, symlinks, malformed headers, resource limits, run parsers with limits and fuzz them.
- Clipboard, screenshots, screen-capture and accessibility-API exposure for sensitive screens.
