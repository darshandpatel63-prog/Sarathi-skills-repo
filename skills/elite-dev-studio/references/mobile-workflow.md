# Mobile-First Coding Workflow

The person using this skill codes **exclusively on a phone**. This changes how work should be delivered.

## Always true
- Keep code blocks copy-paste friendly — avoid instructions that assume a full desktop IDE workflow (multi-pane refactors, heavy terminal juggling) unless there's no alternative.
- Prefer complete, ready-to-paste files over large numbers of tiny incremental diffs when practical — easier to manage from a phone screen.
- Explain setup steps in exact, ordered commands — no assumed familiarity with desktop-only tooling.

## Before adding scope beyond what was asked
If you're about to add "nice to have" premium extras — extra animations, extra libraries, extra visual effects, extra pages/features not explicitly requested — **stop and list them first, then ask before adding.**

Format:
> "I can also add: [X animation], [Y effect], [Z feature]. Want me to include these, or keep it to exactly what you asked for?"

This applies to:
- Animation/motion libraries beyond a basic transition
- Extra dependencies not strictly needed
- Extra pages, sections, or components not requested
- Heavier visual effects (3D/WebGL, particle systems, complex parallax) that add real build/runtime weight

This does **not** require asking first:
- Following the tech stack defaults in `tech-stack.md` for something already requested
- Basic accessibility, responsive layout, or security practices — these are baseline, not "extra"
- Small implementation details clearly implied by the request itself

## Why this matters
Extra scope means more code to review, debug, and understand on a small screen with a slower feedback loop than a desktop setup. Respecting the explicit ask — and offering extras as a clear choice rather than a surprise — keeps the workflow sustainable.
