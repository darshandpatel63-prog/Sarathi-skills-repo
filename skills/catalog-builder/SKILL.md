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
