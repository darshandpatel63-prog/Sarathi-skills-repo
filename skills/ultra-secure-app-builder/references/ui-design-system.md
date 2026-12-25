# Ultra-Premium, One-of-a-Kind UI (Phase 4)

Goal: an app that feels luxury, cinematic and fast - and does **not** look like any app studied in Phase 1. Premium comes from restraint, craft and performance, not from piling on effects.

## Contents
1. The order of work
2. Design DNA template
3. Distinctness Test
4. Premium techniques (mobile)
5. Performance and accessibility budget
6. Screen-state completeness
7. Design deliverables
8. Extras bucket for the Phase 3 gate
9. Adapting across platforms

## 1. The order of work
1. Finish Phase 1-2 first: you need the competitors' looks and users' UI complaints before designing.
2. List what the competitors have in common (the "category look"). That is what you must avoid.
3. Write the Design DNA. 4. Run the Distinctness Test. 5. Then design screens and motion.
Never start from a UI kit's default look; defaults make every app look the same.

## 2. Design DNA template (`DESIGN_DNA.md`)
- **Concept sentence**: the feeling in one line ("a calm night-sky cockpit for your money").
- **Emotion targets**: 3 words users should feel (e.g. calm, in control, delighted).
- **Colour story**: base, accent, semantic (success/warn/error), gradient rules, light AND dark mode. Pick a palette that is not the category's usual one; check contrast (WCAG AA minimum).
- **Type pairing**: one display face + one text face (license-safe, e.g. open-source fonts); scale, weights, line heights; support dynamic type/large fonts.
- **Shape language**: corner radii, border/blur/glow style, depth model (glass, layered, soft shadow). Choose ONE dominant language; mix at most one secondary.
- **Spacing and grid**: 4/8-pt scale, safe areas, thumb zones.
- **Signature motion**: 1-2 unforgettable motions (e.g. a morphing primary button, liquid tab indicator, shared-element transitions) reused consistently. Everything else is quiet.
- **Navigation metaphor**: not automatically a bottom tab bar - consider radial menus, a central action dock, card stacks, gesture-first paging - but only where it improves speed for this app's core task.
- **Iconography and illustration**: one consistent set, custom or open-license; no competitor assets.
- **Sound/haptics** (optional): subtle haptics on key actions.
- **Voice and microcopy**: tone of buttons, errors, empty states.
- **Rules from research**: bullet list of "users reward X / punish Y" from Phase 2.

## 3. Distinctness Test (must pass)
Put the studied apps' key screens (home, core action, profile/settings) next to your concepts and answer:
| Check | Pass condition |
|---|---|
| Squint test: blur the screen - could it be mistaken for a studied app? | No |
| Palette | Not the category default, not an app's brand colours |
| Layout skeleton of home screen | Differs in structure, not just colour |
| Navigation pattern | Justified choice, not copied by habit |
| Signature motion | Present and not found in the studied apps |
| Assets | No copied logos, icons, illustrations, copy or trademarks |
If two or more checks fail, redo the concept. Re-run at Phase 8 on the real screens. "Inspired by" means borrowing a *principle* (e.g. progressive disclosure), never a layout.

## 4. Premium techniques (mobile)
Use what serves the product and the Design DNA:
- Depth and materials: glassmorphism/blur layers (use sparingly - blur is GPU-heavy), soft neumorphic touches for controls, dynamic lighting/gradients responding to scroll or tilt, floating action surfaces.
- Motion: shared-element transitions, spring physics, scroll-linked headers, staggered list reveals, kinetic typography for hero moments, skeleton-to-content morphs, magnetic/press-scale buttons, haptics. Libraries: React Native Reanimated, Gesture Handler, Skia, Lottie/Rive for authored animation, `expo-haptics`. 3D/WebGL via Three.js or Skia only for a hero moment, with a static fallback.
- Typography: large expressive headings, gradient or glowing text for one hero element, tabular numbers for money.
- Data visuals: animated charts that explain, not decorate.
- Delight: premium loaders, celebratory success states, personalised greetings - one per flow at most.
- Dark mode designed on its own, not an inversion.
- Adaptive UI: respects system theme, font scale, reduce-motion, large screens/foldables/tablets.
Mobile-first always: the user codes and tests on a phone, so every component is designed for touch first.

## 5. Performance and accessibility budget
- 60 fps target on a mid-range Android phone; animate transform/opacity on the UI thread (Reanimated worklets), avoid animating layout in lists.
- Cold start under about 2.5 s on mid-range hardware; lazy-load heavy screens; virtualised lists (FlashList/FlatList) with stable keys; optimised/resized images with caching; avoid large blur stacks.
- **Reduce Motion**: if enabled, replace motion with fades; provide a "performance mode" fallback on low-end devices.
- Touch targets at least 44x44 pt (iOS) / 48x48 dp (Android); visible focus; screen-reader labels for every control; semantic roles; colour is never the only signal; contrast AA; supports dynamic type; haptics optional.
- Offline-friendly: cached content and queued actions where the app's value depends on it.
- No dark patterns: no deceptive paywalls, no hidden unsubscribe, no fake urgency.

## 6. Screen-state completeness
Every screen defines: loading (skeleton), empty (with a helpful action), error (human message + retry), offline, partial data, permission denied, slow network, long text/translated text, first-run vs returning. Missing states are what make apps feel cheap.

## 7. Design deliverables
- `DESIGN_DNA.md`, token file (colours, type, spacing, radii, shadows, motion durations/easings) as code, component inventory with states, screen list with flows, motion spec (name, trigger, duration, easing, reduced-motion fallback), and the Distinctness Test results.
- Components built from tokens only - no hard-coded colours in screens.

## 8. Extras bucket for the Phase 3 gate
When you list premium UI/animation extras in Phase 3, each line must name the effect, where it appears, its performance cost (low/med/high), and its fallback. Example: "Liquid tab indicator - bottom nav - low - plain slide on low-end/reduce-motion". The user approves or declines; locked features and basic usability never wait on these.

## 9. Adapting across platforms
One Design DNA, adapted - not a different app per platform. Keep the brand constants identical (palette story, type pairing, shape language, signature motion, voice); adapt layout, navigation and controls to how each platform is used.
| Platform | Adapt |
|---|---|
| Phones | Thumb-zone navigation, gestures, haptics, safe areas |
| Tablets/foldables | Two-pane layouts, adaptive breakpoints, drag and drop |
| Windows | Resizable windows, snap layouts, high-DPI, keyboard shortcuts, context menus, system tray only if useful |
| macOS | Menu bar commands, Cmd shortcuts, toolbar conventions, multiple windows, trackpad gestures |
| Linux | Follow the system theme and portals, tolerate varied window managers and scaling |
| TV/other (if chosen) | 10-foot UI, focus-based navigation, large type, remote or controller input |
Rules:
- Desktop UIs have hover, focus, selection and right-click states and full keyboard navigation; do not force touch gestures onto desktop or tiny touch targets onto phones.
- System dialogs (permissions, file pickers, notifications) keep their native look; do not imitate them.
- Run the Distinctness Test on each platform's key screens, and the performance budget per platform (blur and heavy effects cost differently on each GPU).
- Accessibility per platform: VoiceOver, TalkBack, Narrator/NVDA, Orca, keyboard-only use, high-contrast modes.
- List per-platform differences in the Blueprint platform parity table.
