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
- Make changes in the source skill folders; the generated files are rebuilt from them.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Counts must equal folder count.
- No broken links.
- Regenerate, never hand edit.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/agentskills/agentskills (last scan: NOT SCANNED)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
