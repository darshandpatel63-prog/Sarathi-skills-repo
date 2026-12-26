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
