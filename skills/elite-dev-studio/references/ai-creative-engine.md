# AI Creativity Engine (for AI-powered features inside a product)

This covers making an **AI feature you're building into a product** (chatbot, content generator, recommendation engine, AI assistant inside the app) genuinely creative and high-quality — not making Claude-the-assistant's own conversation style different (that's a separate concern, outside this skill's scope).

## When this applies
Any time the product includes: an AI chat feature, content/copy generation, personalized recommendations, AI-driven design suggestions, an in-app assistant, or similar.

## Prompt design for creative AI features
- Give the underlying model (via system prompt) a clear **persona and constraints** — creativity works best inside defined boundaries, not a totally open instruction.
- Provide concrete **positive and negative examples** in the prompt when output quality/format matters (few-shot beats abstract description).
- For generative/creative output, explicitly ask for **multiple distinct options** rather than one "safe average" answer, then let the product surface variety to the user.
- Separate "brainstorm" calls (temperature/creativity higher) from "finalize" calls (more deterministic) when the feature has both stages.

## Product-level creativity patterns
- **Personalization**: feed relevant user context into the prompt so output feels tailored, not generic — but only data the user actually consented to (see `security-privacy.md`).
- **Iteration loops**: let users regenerate/refine AI output rather than a single take — creativity products feel better with fast iteration.
- **Guardrails without blandness**: content moderation and safety filters should catch genuinely harmful output without flattening every response into the same cautious tone — tune constraints narrowly.

## Technical implementation
- Use `tech-stack.md`'s AI integration section (server-side API calls, vector DB for RAG/context) as the default.
- Stream responses to the UI when generation takes more than ~1–2 seconds — perceived creativity/responsiveness matters as much as the output itself.
- Log/evaluate output quality over time if the feature is core to the product — creativity claims should be checked against real user feedback, not assumed.

## Honesty check
Never claim an AI feature "understands," "feels," or "thinks" in the product's user-facing copy — describe what it actually does (generates, suggests, personalizes based on X). Overselling AI capability to end users is a trust risk, not a creativity win.
