---
name: skill-updater
description: "Compare upstream changes with local skills and propose safe updates."
metadata:
  category: management
  version: "1.0"
---

# Skill Updater

## Inputs
Recorded source and commit. Ask only for what is missing.

## Workflow
1. Fetch upstream.
2. Diff from the recorded commit.
3. List breaking or risky changes.
4. Back up local edits.
5. Apply only after approval.
6. Re-run tests.

## Quality checks
- Local changes are preserved.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Never auto-update.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Show the diff before changing.
- Flag new scripts and network calls.
- Keep a rollback copy.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/vercel-labs/skills (last scan: CAUTION)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
