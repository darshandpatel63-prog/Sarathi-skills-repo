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


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/vercel-labs/skills at commit `cf40f6eb937e`

