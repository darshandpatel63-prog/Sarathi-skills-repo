# Engine and Platform Selection

Pick from the game's needs, not habit. Re-check current engine versions, licensing and platform support via web search before committing; these change.

## Decision inputs
1. Targets (Android, iOS, PC, macOS, Linux, console, web only if explicitly requested)
2. Dimension and visual ambition (2D, stylized 3D, high-fidelity 3D)
3. Performance class (low-end mobile ... high-end PC/console)
4. Multiplayer needs (none, local, online co-op, competitive server-authoritative)
5. Team/tooling (can the build run headless in CI? does the user have only a phone?)
6. Distribution and monetization (store SDKs for ads/IAP, Steam, consoles)
7. License cost and revenue terms

## Rough guide (verify current terms)
| Need | Strong candidates | Notes |
|---|---|---|
| 2D or light 3D, small team, open license, headless CI export | Godot | Lightweight, MIT license, scriptable headless export; smaller 3D/console ecosystem |
| Mobile-first 2D/3D, broad store SDK/ads/IAP support, large asset ecosystem | Unity | Check current runtime/pricing terms; CI builds typically need a license activation |
| High-fidelity 3D PC/console | Unreal Engine | Heavy builds; check royalty terms; mobile needs careful budgets |
| Tiny, highly specific, or performance-critical game | Native/custom (e.g. Kotlin/Swift + OpenGL/Vulkan/Metal, SDL, raylib, MonoGame) | More work for tooling, input, audio, store SDKs; justify the choice |
| Browser game | Only if the user explicitly asks | Then web tech is correct (rule 1) |

## Platform specifics to remember
- Android: AAB for Play Store, APK for sideloading; keystore signing; target SDK requirement; low-end RAM/GPU budgets.
- iOS: requires macOS + Xcode + Apple Developer signing; cannot be built on Linux.
- Windows/macOS/Linux: installer or archive; macOS needs signing/notarization for smooth install.
- Consoles: licensed SDKs and dev kits; mark BLOCKED unless the user has access.

## Decision note format
Engine: X. Why: ... Targets: ... License/fees: ... Rejected: Y (reason), Z (reason).
