---
name: catalog-builder
description: "Generate CATALOG.md and SKILL_INDEX.json from installed skills."
metadata:
  category: management
  version: "1.0"
---

# Catalog Builder

## Inputs
Library root. Ask only for what is missing.

## Workflow
1. Run scripts/build_catalog.py.
2. Review the diff.
3. Commit both files together.

## Quality checks
- Entry count equals skill folders.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Edit skills, not generated files.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Counts must equal folder count.
- No broken links.
- Regenerate, never hand edit.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/agentskills/agentskills at commit `83021e2be457`

