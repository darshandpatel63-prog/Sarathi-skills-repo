# Permissions Playbook (Phases 6, 7, 8)

Claude writes the permission-request code itself. If a locked feature (or an approved extra) needs a permission - file access for a compressor, storage for large downloads, microphone, camera, notifications - add the manifest/plist/entitlement declarations and the request flow directly, **without asking the user first**. Then tell the user afterwards through `PERMISSIONS.md`.

Why direct adding is safe: it is only done under least privilege, just-in-time requests, narrowest scope and full transparency, as below. Why some permissions are still gated: they are dangerous, store-restricted, or have a safer alternative.

OS permission names and rules change with every release - verify current names and store policies by search before writing code.

## Contents
1. Three tiers
2. Feature -> permission map
3. Just-in-time request flow
4. Stack-agnostic code pattern
5. Declaration files
6. Large files, downloads and compressors
7. PERMISSIONS.md
8. Permission audit and tests
9. Store rules

## 1. Three tiers
| Tier | Rule | Examples |
|---|---|---|
| **A - add directly** | Needed by a locked or approved feature; request at the moment of use | Camera, microphone, photo/media pick, notifications, while-in-use location, Bluetooth for a device feature, contacts (only if the feature is about contacts), biometrics, file open/save |
| **B - add directly, but narrow the design** | A broad permission exists but a narrower mechanism does the job - use that instead | Files/storage -> system file picker / save dialog (SAF, `UIDocumentPicker`, portals, MSIX pickers) instead of broad storage; photos -> system photo picker; saving a file -> create-document/save dialog or the Downloads collection |
| **C - never add silently** | Store-restricted, high-risk or privacy-heavy. Explain why it is needed, the review/policy risk and the alternative, then ask the user once | All-files access (Android `MANAGE_EXTERNAL_STORAGE`), background location, SMS/call log, accessibility service, query-all-packages, overlay/draw-over-apps, device admin, VPN service, advertising/tracking ID, screen recording/input monitoring/full-disk access on macOS, administrator elevation on Windows, `--filesystem=host`/`--device=all` in Flatpak, broad file-system capabilities in MSIX |

A permission needed only by an *unapproved* extra is not added (it waits for the Phase 3 gate).

## 2. Feature -> permission map (verify names against current docs)
| Need | Android | iOS | macOS | Windows | Linux |
|---|---|---|---|---|---|
| Camera | `CAMERA` | `NSCameraUsageDescription` | sandbox camera entitlement + usage string | `webcam` capability (packaged apps) / privacy setting | Portal / Flatpak camera access |
| Microphone | `RECORD_AUDIO` | `NSMicrophoneUsageDescription` | audio-input entitlement + usage string | `microphone` capability | Portal / Flatpak audio |
| Photos / media | Photo picker (no permission) or `READ_MEDIA_*` / partial access | `PHPicker` (no permission) or `NSPhotoLibraryUsageDescription`; save-only `NSPhotoLibraryAddUsageDescription` | user-selected files entitlement | file pickers | File Chooser portal |
| Open/save files | Storage Access Framework (open/create document) | `UIDocumentPicker` | user-selected read/write entitlement | file open/save pickers | File Chooser portal |
| Large or background downloads | Foreground service (data transfer) or system download manager + notification permission | Background `URLSession` | normal network client entitlement | normal; use Background Transfer/ app logic | normal |
| Notifications | `POST_NOTIFICATIONS` (recent Android) | notification authorization request | notification authorization | system toast settings | desktop notification portal |
| Location | `ACCESS_COARSE/FINE_LOCATION` (while in use first) | `NSLocationWhenInUseUsageDescription` | location entitlement + usage string | `location` capability | portal |
| Bluetooth | `BLUETOOTH_SCAN/CONNECT` (declare no location use if true) | `NSBluetoothAlwaysUsageDescription` | bluetooth entitlement | `bluetooth` capability | BlueZ via portal/permissions |
| Contacts | `READ_CONTACTS` | `NSContactsUsageDescription` | contacts entitlement | `contacts` capability | n/a |
| Biometrics | `USE_BIOMETRIC` | `NSFaceIDUsageDescription` | `LocalAuthentication` | Windows Hello | polkit/fprintd where present |
| Network | `INTERNET`, `ACCESS_NETWORK_STATE` | none (ATS applies) | network client entitlement | `internetClient` capability | network access in Flatpak/Snap |

Every row you use must also be added to `DATA_MAP.md` if it touches personal data (`data-privacy.md`).

## 3. Just-in-time request flow
1. Ask **only when the user taps the feature that needs it**, never at launch.
2. Check the state first. If granted (or limited but sufficient) -> proceed.
3. If not yet asked -> show a short in-app explanation in plain words ("To compress files, pick them with the system file picker - no broad storage access needed") with Continue / Not now, then the system prompt.
4. Handle every outcome: **granted**, **limited/partial** (e.g. selected photos only), **denied** (explain what still works), **blocked/permanently denied** (offer a button that opens system settings; never loop the prompt), **unavailable** (no hardware/policy-disabled).
5. Degrade gracefully: the app stays usable; only the dependent feature is disabled with a clear message.
6. Request the least: coarse before precise location, while-in-use before background, picker before library access, one-time access where the OS offers it.
7. Re-check on resume - users can revoke in settings at any time.
8. Never log permission state together with personal identifiers.

## 4. Stack-agnostic code pattern
Put permissions behind one service, with one adapter per platform/framework. This keeps the UI identical everywhere and makes the flow testable.
```ts
export type PermissionKind =
  | 'camera' | 'microphone' | 'photos' | 'notifications' | 'location' | 'contacts' | 'bluetooth';
export type PermissionState =
  | 'granted' | 'limited' | 'denied' | 'blocked' | 'undetermined' | 'unavailable';

export interface PermissionAdapter {            // one implementation per platform/framework
  check(kind: PermissionKind): Promise<PermissionState>;
  request(kind: PermissionKind): Promise<PermissionState>;
  openSettings(): Promise<void>;
}
export interface PermissionUi {                  // app-specific wording and dialogs
  explain(kind: PermissionKind): Promise<boolean>;      // true = user continues
  offerSettings(kind: PermissionKind): Promise<void>;
}

export async function ensurePermission(
  kind: PermissionKind, adapter: PermissionAdapter, ui: PermissionUi,
): Promise<boolean> {
  const state = await adapter.check(kind);
  if (state === 'granted' || state === 'limited') return true;
  if (state === 'unavailable') return false;
  if (state === 'blocked') { await ui.offerSettings(kind); return false; }
  if (!(await ui.explain(kind))) return false;           // "Not now"
  const result = await adapter.request(kind);
  if (result === 'blocked') await ui.offerSettings(kind);
  return result === 'granted' || result === 'limited';
}
```
Write the equivalent in the chosen language (Dart, Kotlin, Swift, Rust) with the same shape. Use well-maintained official or widely used permission/picker libraries rather than hand-rolling OS calls; verify they are current.

## 5. Declaration files
Claude generates and keeps in sync, per platform:
- Android `AndroidManifest.xml` (and Gradle config), iOS `Info.plist` purpose strings, macOS entitlements + `Info.plist`, Windows MSIX manifest capabilities, Flatpak/Snap manifest permissions.
- Purpose strings are specific and honest ("Used to scan documents you choose to compress"), in every supported language - vague strings are a common review rejection.
- Declare only what code uses; remove anything unused; no permission "just in case".
- Android: set sensible `maxSdkVersion` for legacy permissions; keep `allowBackup` off and cleartext off (see security checklist).

## 6. Large files, downloads and compressors
- **File compressor/archiver or any app that opens user files**: let the user pick input files/folders with the system picker (tier B) and choose the output location with a save dialog or the system Downloads collection; no broad storage permission. Check free space before writing; stream instead of loading whole files in memory; write to a temp file in the app sandbox, then move; clean temp files; show progress and allow cancel.
- **Apps that download big files (games, maps, models, media)**: resumable downloads with range requests, integrity check (hash/signature) after download, free-space check, Wi-Fi-only option (respect the user's data), background execution through the platform mechanism (Android foreground service/DownloadManager with a visible notification, iOS background `URLSession`), notification permission requested only when the first long task starts, retry with backoff, quota/disk cleanup UI.
- Untrusted archives and files: see the untrusted-files bullet in `platform-matrix.md` section 9 (path traversal, decompression bombs, symlinks, size/ratio limits).
- Camera/microphone apps: show a visible recording indicator, stop capture when backgrounded, never record without an explicit user action, store recordings in app-private storage unless the user exports.

## 7. PERMISSIONS.md (generated after the code, shown to the user)
| Permission | Platforms | Feature | Why needed | When requested | If denied | Data touched (DATA_MAP ref) | Store declaration needed? |
|---|---|---|---|---|---|---|---|
Also list "Tier C permissions NOT added" with the safer alternative used, and anything awaiting the user's decision.

## 8. Permission audit and tests
Phase 8 steps, recorded in `SECURITY_REGRESSION.md`:
1. **Drift check**: declared permissions == permissions actually used in code == permissions listed in `PERMISSIONS.md`. Any difference fails the gate.
2. Allow-list test: a CI test fails if a new permission or capability appears in a manifest/plist/entitlement file without a matching entry (this is also a security-sensitive trigger in the regression map).
3. UX tests per outcome: granted, limited, denied, blocked, revoked-while-running.
4. Store forms (Play data safety/permission declarations, Apple privacy labels/purpose strings) match `PERMISSIONS.md` and `DATA_MAP.md`.

## 9. Store rules (verify current policy)
- Google Play restricts all-files access, background location, SMS/call log and similar; they need a declared core use case and review.
- Apple rejects missing/vague purpose strings and permission prompts at launch with no context.
- Mac App Store needs App Sandbox; direct macOS distribution needs hardened runtime and notarization.
- Microsoft Store restricts some capabilities (broad file access) and requires declaration.
- Flathub reviews broad filesystem/device access; prefer portals.
