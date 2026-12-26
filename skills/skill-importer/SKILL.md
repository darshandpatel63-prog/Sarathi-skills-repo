---
name: skill-importer
description: "Import selected, reviewed skills while keeping license and attribution. Use after a source review."
metadata:
  category: management
  version: "1.0"
---

# Skill Importer

## Inputs
Reviewed source, chosen skill path. Ask only for what is missing.

## Workflow
1. Confirm the license allows redistribution, otherwise link only.
2. Check for duplicates.
3. Copy only the chosen folder.
4. Keep LICENSE and NOTICE.
5. Record source URL, path, commit and date in SOURCES.md.

## Quality checks
- Validator passes and provenance is recorded.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Ask before cloning and before writing into the library.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Copy one folder only.
- Keep the license file beside it.
- Verify the copy with a file hash.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/vercel-labs/skills at commit `cf40f6eb937e`
- https://github.com/agentskills/agentskills at commit `83021e2be457`

