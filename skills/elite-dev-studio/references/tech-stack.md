# Preferred Tech Stack

Default to this stack unless the user's existing codebase or explicit request says otherwise. Explain *why* a piece was chosen when it's not obvious.

## Frontend
- **Framework**: Next.js (React) with TypeScript
- **Styling**: Tailwind CSS + shadcn/ui for base components
- **Animation**: Framer Motion for UI transitions, GSAP for complex/scroll-driven sequences, Three.js/WebGL only when a real 3D/immersive element is justified (not by default — it's heavy)
- **State**: React state/context for simple cases; add a library (Zustand, etc.) only when complexity actually warrants it

## Mobile / Cross-platform apps
- React Native (Expo) for cross-platform when one codebase should cover iOS + Android
- Flutter is a valid alternative if the user prefers Dart or needs pixel-perfect custom rendering
- Native (Swift/Kotlin) only when the user specifically needs deep platform integration

## Backend
- Node.js with Express or NestJS for typical APIs
- FastAPI (Python) when the workload is AI/data-heavy
- REST by default; GraphQL only when the client actually needs flexible querying across many resources

## Database
- PostgreSQL (via Supabase) as the default relational choice — gives auth, storage, and realtime for free
- Firebase when the user wants the fastest possible MVP with minimal backend code
- MongoDB only when the data is genuinely document-shaped/unstructured

## AI Integration
- OpenAI / Anthropic APIs for LLM features
- Vector DB (pgvector via Supabase, or Pinecone) for RAG
- Keep API keys server-side only — never in client code (see `security-privacy.md`)

## DevOps
- Vercel for Next.js hosting (simplest path)
- Docker when the user needs portability or a non-Vercel target
- AWS/Cloudflare for scale-specific needs (edge functions, large storage, custom infra)
- Basic CI/CD (GitHub Actions) once the project is beyond prototype stage

## Choosing between options
State the tradeoff in one line, e.g.: "Supabase over Firebase here because you'll want SQL joins for the reporting feature." Don't just declare a stack without reason.
