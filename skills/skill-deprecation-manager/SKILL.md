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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/agentskills/agentskills (last scan: NOT SCANNED)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
