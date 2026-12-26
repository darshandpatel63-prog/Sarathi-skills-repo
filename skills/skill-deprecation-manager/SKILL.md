---
name: skill-deprecation-manager
description: "Mark outdated or unsafe skills and point to replacements."
metadata:
  category: management
  version: "1.0"
---

# Skill Deprecation Manager

## Inputs
Skill and reason. Ask only for what is missing.

## Workflow
1. State reason, date and risk.
2. Add a deprecation note to the description.
3. Name a replacement.
4. Log in CHANGELOG.md.

## Quality checks
- Users can see the migration path.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Ask before deleting anything.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Give date, reason and replacement.
- Keep old files until approved.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/agentskills/agentskills at commit `83021e2be457`

