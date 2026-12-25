# Catalog

Repos checked to exist on 2026-12-25. Commit = the version seen that day. Not security audited.

## Documents, PDF, Excel, slides, design
- Repo: https://github.com/anthropics/skills
- Commit: `719bc4d770751e89b8937629f83a2f87bcdef070`
- Use when: Word, PDF, Excel, PowerPoint, artifact design, building new skills
- Ask first: Output format? Audience? Existing file or template?
- Warning: Licences differ per folder; document skills are source-available. Skip if the app already has these built in.

## Video from React code
- Repo: https://github.com/remotion-dev/skills
- Commit: `2d814248b8204fd4ee081ec67a8d334f020a3b88`
- Use when: User already works in React, or needs data-driven video
- Ask first: Duration, aspect ratio, assets, commercial use?
- Warning: Remotion needs a paid company licence above a small team size.

## Motion graphics from HTML
- Repo: https://github.com/heygen-com/hyperframes
- Commit: `155c3e85d7187aedfee7138bfbbde2424ca00577`
- Use when: Explainers, captions, intros, overlays
- Ask first: Duration, 9:16 or 16:9, style, music?
- Warning: Telemetry: set HYPERFRAMES_NO_TELEMETRY=1. Some features need API keys.

## Cutting recorded footage
- Repo: https://github.com/browser-use/video-use
- Commit: `43cfc566833548093455c9d4a46bd69913b7e552`
- Use when: Trim filler and join talking-head clips
- Ask first: Which clips, what to keep, may audio go to ElevenLabs?
- Warning: Sends audio to ElevenLabs (API key, may cost money). Offer local faster-whisper first.

## Web animation
- Repo: https://github.com/greensock/gsap-skills
- Commit: `aed9cfd3277740755f6bfc1155c7aa645403b760`
- Use when: Timelines and scroll animation on websites
- Ask first: Which page, how much motion, mobile targets?
- Warning: Respect reduced-motion.

## 3D and visual effects
- Repo: https://github.com/cloudai-x/threejs-skills
- Commit: `9dd1234d3a3bbc23be6d0d46bce63c2962b940c6`
- Use when: Three.js scenes, shaders, post-processing
- Ask first: Goal of the 3D, low-end phone support?
- Warning: Watch performance on phones.

## Game development
- Repo: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- Commit: `2edd54a2af7234030770e862b155057df79988be`
- Use when: Godot, Unity, Unreal, web games
- Ask first: Engine, platform, 2D or 3D, genre?
- Warning: Install only the router plus the chosen engine. Use this original, not forks.

## Science, medicine, data analysis
- Repo: https://github.com/K-Dense-AI/scientific-agent-skills
- Commit: `e4e38c16181e688f379e7fbe287a9fae882b447d`
- Use when: Research, statistics, bio/chem/clinical analysis
- Ask first: Data source, question, is there patient data?
- Warning: Never upload identifiable patient data. Not medical advice. Install single skills only.

## React and web best practice
- Repo: https://github.com/vercel-labs/agent-skills
- Commit: `18e8440f8e9eebe072fe1617bf19af957e942a97`
- Use when: Review React/Next.js code and UI
- Ask first: Framework and version?

## Finding more skills
- Repo: https://github.com/vercel-labs/skills
- Commit: `cf40f6eb937e8ec9212250622e95d59b276f6802`
- Use when: No entry here fits the task
- Ask first: What exactly is the task?
- Warning: Search results are unvetted: review before install.

## Database and auth
- Repo: https://github.com/supabase/agent-skills
- Commit: `c9be0e931b7930f7d02126d04774d904c381e7d7`
- Use when: Supabase or Postgres schema, RLS, queries
- Ask first: Project stage, is it production?
- Warning: Never run destructive SQL without approval.

## Mobile apps
- Repo: https://github.com/expo/skills
- Commit: `759923e0f388dbdab41d014a47fbf87a74bf6621`
- Use when: React Native / Expo apps and builds
- Ask first: Android, iOS or both? Store release?
- Warning: Cloud builds may cost money.

## Security audit
- Repo: https://github.com/trailofbits/skills
- Commit: `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5`
- Use when: Audit your own code
- Ask first: Which code, and do you own it?
- Warning: CC BY-SA licence. Only audit code you are authorised to test.

## Planning, debugging, testing
- Repo: https://github.com/obra/superpowers
- Commit: `522986dabe61efd8bee711a6ffe30df679cf6195`
- Use when: Large coding work needing plan, tests, review
- Ask first: Full workflow or quick fix?
- Warning: Very directive workflow; can clash with other workflow skills.

## Marketing and growth
- Repo: https://github.com/coreyhaines31/marketingskills
- Commit: `52e78c716af775e50b80f72025413872aa0b09b5`
- Use when: SEO, copy, ads, launch
- Ask first: Product, audience, budget?
- Warning: No fake reviews or spam.

## Azure and Microsoft
- Repo: https://github.com/microsoft/skills
- Commit: `a50fc3f32c922763fef923d8ce4623fd5badbf73`
- Use when: Azure SDK work
- Ask first: Which service and language?
- Warning: Install single skills; cloud resources cost money.

## Word, PowerPoint, Excel, PDF
- Repo: https://github.com/anthropics/skills
- Commit: `719bc4d770751e89b8937629f83a2f87bcdef070`
- Use when: .docx .pptx .xlsx .pdf files: https://github.com/anthropics/skills/tree/main/skills/docx , https://github.com/anthropics/skills/tree/main/skills/pptx , https://github.com/anthropics/skills/tree/main/skills/xlsx , https://github.com/anthropics/skills/tree/main/skills/pdf
- Ask first: Which file type, template, language?
- Warning: Source-available: check each LICENSE.txt. Skip if already built in.

## OpenAI skills catalog
- Repo: https://github.com/openai/skills
- Commit: `49f948faa9258a0c61caceaf225e179651397431`
- Use when: Codex workflows, PDF
- Ask first: Which agent?

## ML and AI models
- Repo: https://github.com/huggingface/skills
- Commit: `a36995947892afcd42e27f168c9d9962f54ff273`
- Use when: Datasets, training, models
- Ask first: Model, data, compute budget?
- Warning: Cloud jobs cost money.

## Cloudflare
- Repo: https://github.com/cloudflare/skills
- Commit: `632f781b4a1f889050af7dbf70e83375135ba1ad`
- Use when: Workers and hosting
- Ask first: Free or paid plan?
- Warning: Deploy needs approval.

## Payments
- Repo: https://github.com/stripe/ai
- Commit: `335fe82ee80360ef58431ed621446dcc5ecad105`
- Use when: Stripe integration
- Ask first: Test or live mode?
- Warning: Test mode first. Never paste live keys.

## Code review and errors
- Repo: https://github.com/getsentry/skills
- Commit: `6bc9c0e69772c3511c424a063e78f396566927dd`
- Use when: Review, debugging, Sentry
- Ask first: Which repo?

## Figma design to code
- Repo: https://github.com/figma/mcp-server-guide
- Commit: `e72fb1f3551281c6e044c1fc6fcdb7e70317ff1e`
- Use when: Figma files
- Ask first: Figma link?
- Warning: Needs a Figma account.

## Flutter
- Repo: https://github.com/flutter/skills
- Commit: `4525385100af3536abbe04230bcf2fea265ae56d`
- Use when: Flutter apps
- Ask first: Target platforms?

## Android
- Repo: https://github.com/android/skills
- Commit: `c3391a1fd07434c7d4e4b34838cbca26e5f569d0`
- Use when: Native Android
- Ask first: Kotlin or Java, min version?

## Firebase
- Repo: https://github.com/firebase/agent-skills
- Commit: `0cda37b501bfe644b95e821bbf872de4f6efe820`
- Use when: Firebase backend
- Ask first: Production project?
- Warning: Billing risk.

## Google Cloud and products
- Repo: https://github.com/google/skills
- Commit: `89b3b354b947a4a19d5f729591f52c4542526eb4`
- Use when: Google services
- Ask first: Which product?
- Warning: Install single skills.

## GPU and NVIDIA
- Repo: https://github.com/NVIDIA/skills
- Commit: `6082b69f5fc93f713e7a5a59f6a54708e34bb82d`
- Use when: CUDA and AI infrastructure
- Ask first: Hardware?
- Warning: Install single skills.

## Voice and audio
- Repo: https://github.com/elevenlabs/skills
- Commit: `0b96c4747da23706eb3dcd1a305f3424417d3c10`
- Use when: Speech and sound generation
- Ask first: Voice consent, budget?
- Warning: Paid API. No cloning a voice without consent.

## Neon Postgres
- Repo: https://github.com/neondatabase/agent-skills
- Commit: `5f2ade383126f871c904c69c166b07026709302a`
- Use when: Neon database
- Ask first: Production?

## Engineering habits
- Repo: https://github.com/mattpocock/skills
- Commit: `688f28b1fffc493a91d0d92f4a41ec1a8a853194`
- Use when: Specs, tests, TypeScript work
- Ask first: Which workflow?

## Notes
- Repo: https://github.com/kepano/obsidian-skills
- Commit: `43d0e1faa2c671b07264cfd5e2406d6f5745eba5`
- Use when: Obsidian vaults
- Ask first: Vault backed up?

## Office and business roles
- Repo: https://github.com/anthropics/knowledge-work-plugins
- Commit: `cda82fc853026cda5cfac488ea6d931cf5c89859`
- Use when: Sales, HR, legal, support, product work
- Ask first: Role and task?
- Warning: Not professional advice.

## Finance
- Repo: https://github.com/anthropics/financial-services
- Commit: `18162e3e891fc005e5e44523e392e73a1a202da8`
- Use when: Financial analysis
- Ask first: Data source, purpose?
- Warning: Not financial advice. No bank logins.

## Big index: curated list
- Repo: https://github.com/VoltAgent/awesome-agent-skills
- Commit: `ce4763dc3ae92b1b6d1afb95ac8fc3d3fcdabdad`
- Use when: Nothing above fits
- Ask first: Exact task?
- Warning: A list of links; vet each.

## Big index: community
- Repo: https://github.com/ComposioHQ/awesome-claude-skills
- Commit: `be2a406907dbc61b73e6827ded415c96139d13a2`
- Use when: Nothing above fits
- Ask first: Exact task?
- Warning: Unvetted community content.

## Big index: mega collection
- Repo: https://github.com/sickn33/antigravity-awesome-skills
- Commit: `45678770bf069ea32d8d3bbed34496e2ce6f1c74`
- Use when: Last resort search
- Ask first: Exact task?
- Warning: Thousands of unvetted skills. Never install all.

## Tools (not skills; install only when needed)
- https://github.com/FFmpeg/FFmpeg : cut, join, render
- https://github.com/SYSTRAN/faster-whisper : local transcription

## Extra, with cautions
- https://github.com/nateherkai/herk-edit-kit : editing style kit. Overlaps HyperFrames; do not install both. Mentions many paid API keys.
- https://github.com/Leonxlnx/earshot : sound effects. Optional Gemini upload needs consent.
- https://github.com/Vibha-Ramprakash/claude-video-effects : NON-COMMERCIAL licence only.

## Students and teachers
- https://github.com/GarethManning/claude-education-skills (commit `17b648edd3aeab085f3cae80c5c0d769b71cf7c1`): Lesson planning and learning-science methods. Warning: CC BY-SA 4.0.
- https://github.com/Imbad0202/academic-research-skills (commit `ad71031f8f5095a07526de73c65ce26b6b468c2b`): Research, paper writing and review. Follow your institution's AI rules.. Warning: NON-COMMERCIAL licence (CC BY-NC 4.0).

## Developers
- https://github.com/github/awesome-copilot (commit `72b50b3a8e3730d0d4f715cb8202740894414f74`): Skills and instructions for GitHub Copilot.
- https://github.com/google-gemini/gemini-skills (commit `f4f25e3c8b55af599231b0a00f97dfd56d031cb2`): Gemini API and SDK work. Warning: Gemini.
- https://github.com/gemini-cli-extensions/workspace (commit `089927ead01433f38c65c12cdcd2ed9a18165277`): Google Workspace from Gemini CLI. Warning: Needs Google account access; review permissions.
- https://github.com/PatrickJS/awesome-cursorrules (commit `b044f956f021b6e8877f16781bcfc466a6a120e9`): Rule files for Cursor (not SKILL.md).
- https://github.com/addyosmani/agent-skills (commit `702dac3bb2282d8c88c003acb15070e21331cd08`): Engineering workflows.
- https://github.com/wshobson/agents (commit `6bd882757248cbe78282d8625b61fec169bf3045`): Agents and skills collection. Warning: Install single items.
- https://github.com/anthropics/claude-plugins-official (commit `c9308d8f85c0dd11919e9c9620743e5246980241`): Claude Code plugin directory. Warning: Check each plugin.
- https://github.com/makenotion/claude-code-notion-plugin (commit `b843b2850319cfa1ce03a7e1d4743448cd80e4e2`): Notion work. Warning: Needs Notion access.
- https://github.com/apify/agent-skills (commit `64aa987a6c6d1609a09aa6ed717c5ba8687e1392`): Web data collection. Warning: Paid service; respect site terms and privacy.

## File tools (tools, not skills)
- https://github.com/microsoft/markitdown (commit `3ad018d01cdd2227f8e0942c18b199df547503b5`): Read many formats as Markdown.
- https://github.com/docling-project/docling (commit `078f9e9f61ea2280d8aa96be6eb82f83ed95a52e`): Parse PDF, Office and scans.
- https://github.com/jgm/pandoc (commit `94dc4a9f4f2738d3b1bf29b2203a9aae4f6caa54`): Convert documents.
- https://github.com/ImageMagick/ImageMagick (commit `fdc0dd980a719a347d401546044a43560a86cd15`): Edit images.
- https://github.com/tesseract-ocr/tesseract (commit `0142c03a6f4e6cc14f3548163a598d189c3f7a6e`): OCR.
