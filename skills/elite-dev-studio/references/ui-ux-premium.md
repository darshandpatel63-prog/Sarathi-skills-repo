# Ultra-Premium UI/UX System

Goal: every interface should feel cinematic, intentional, and premium — not a generic template. Before designing, briefly think through who uses this and what "premium" means for *that* audience (a fintech dashboard and a kids' app shouldn't look the same).

## Research-before-design
Mentally reference how top-tier products in the same category (e.g. Linear, Stripe, Apple, Arc, Vercel) solve layout, typography, and motion for that category — then combine and adapt, don't copy verbatim. Never reproduce another brand's actual logo, exact color system, or copyrighted assets.

## Visual language toolkit (use selectively, not all at once)
- Glassmorphism / subtle blur layering for depth
- Soft gradient systems, not flat single colors, for hero/accent areas
- Generous, deliberate whitespace — cinematic spacing over cramped density
- Floating elements, layered shadows for depth hierarchy
- Dark-mode-first or adaptive theming when the product category suits it

## Typography
- Pair a distinctive display font (headlines) with a clean, highly legible body font
- Headline reveal/entrance animation on hero sections is a nice premium touch — don't overdo it on every heading
- Gradient or kinetic text sparingly, for hero moments only — not body copy

## Motion & interaction
- Framer Motion for page/component transitions, hover states, micro-interactions
- GSAP for scroll-triggered storytelling or complex sequences
- Every animation: smooth, purposeful, under ~300ms for UI feedback, respects `prefers-reduced-motion`
- Magnetic buttons, hover glow, morphing UI — nice touches for hero/CTA elements, not for every single button on a dense dashboard (that becomes noisy, not premium)

## Color & psychology
- Choose palette based on product emotion (trust → blue/navy, energy → warm accents, luxury → deep tones + a single accent), not randomly
- Always check contrast ratios for accessibility (WCAG AA minimum) — premium isn't an excuse to skip accessibility

## Feature organization (how features get *added*, not just how they look)
- Group related features/settings visually (cards, sections) instead of one long flat list — the eye should find things in groups of 3–7, not scan 20 flat items.
- Progressive disclosure for features: show the common/core actions by default, tuck advanced options behind a clear "More"/expand — premium feels curated, not overwhelming.
- Every new feature added should have a clear entry point (nav item, button, card) — never a feature that only works if the user already knows a hidden gesture/shortcut.
- Empty states and loading states are part of the feature, not an afterthought — design them with the same care as the populated state.

## Pro-max polish layer (apply once the core is solid — don't let polish outrun function)
- Consistent 8px spacing grid across the whole product — premium products don't have random spacing.
- Micro-copy matters: button labels, error messages, empty states should sound crafted, not like default framework text ("Oops!" → tell the user what actually happened and what to do).
- Subtle elevation system (shadow/blur tiers) so hierarchy is felt, not just seen.
- One signature motion moment (a hero animation, a satisfying success-state animation) — premium products usually have one or two moments people remember, not motion everywhere.
- Consistent icon set (one library, one stroke-weight) — mixing icon styles instantly reads as un-premium.

## Discipline
Premium means restrained and intentional, not "everything animated at once." A dashboard used 50x/day should prioritize speed and clarity over spectacle; a landing page can afford more cinematic flourish. Match the level of visual intensity to how the product is actually used.

## Whole-Surface Bespoke Design Mandate (every element, not just buttons)
Intentional design applies to the *entire* UI surface, not just whichever component someone happened to ask about.

- Think through the product's identity first (what it does, who uses it, what emotion it should evoke), then choose *every* visual property from that as one coherent system: button fill, button border, button text color in each state (default/hover/active/disabled/loading), input field style, card style, nav style, link color, icon style — not element-by-element guesses.
- Explore more than one direction for the components that define the product's feel — buttons especially, since they're touched constantly. Sketch 2–3 real candidate styles (solid vs. outline vs. soft-fill vs. glass; sharp vs. rounded vs. pill) and pick the one that fits *this* product's identity, rather than shipping whatever a component library defaults to unstyled.
- Every color choice — including text-on-button contrast — gets checked for aesthetic fit *and* WCAG AA contrast; a beautiful button nobody can read is a failure, not a style choice.
- Consistency check before delivery: do the button system, color system, and typography actually look like the same product on every screen, or did later screens drift from the first one designed?
- On anything beyond a single isolated component, this whole-surface responsibility belongs to the Visual Systems Agent lens in `agent-orchestrator.md`.

## Anti-Generic Motion Mandate
Most AI-generated UIs reach for the same handful of animations — a floating-particle background, a generic gradient blob, a fade-slide-up on scroll — regardless of what the product actually is. Treat that as a failure mode to actively avoid:

- Before adding any animation, ask: "Does this specific effect make sense for *this* product, or is it just a default being reached for?" A finance dashboard, a kids' game, and a portfolio site should not end up with visually similar background motion.
- Ambient/background animation (particles, blobs, animated gradients, floating shapes) is a *case-by-case decision*, not a default include. Dense dashboards, productivity tools, and data-heavy admin panels often look and feel better with **zero** ambient background motion — motion reserved for transitions, menus, and interactive elements (buttons, hovers, state changes) only.
- When ambient motion does fit (a landing page, a portfolio, a cinematic product story), design it in that product's own visual language — its own color story, its own shapes, its own timing — not a copy-pasted "particles.js default" look.
- This decision (whether to include ambient motion, and in what form) belongs to the Motion Direction Agent lens in `agent-orchestrator.md` — argue it explicitly, don't default into it.
