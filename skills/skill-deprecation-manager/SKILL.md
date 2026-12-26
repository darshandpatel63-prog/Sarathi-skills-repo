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
