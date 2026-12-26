---
name: code-review-security
description: "Review code for bugs, security and privacy problems."
metadata:
  category: development
  version: "1.0"
---

# Code Review Security

## Inputs
Diff or project you own. Ask only for what is missing.

## Workflow
1. Check inputs, auth, secrets, dependencies.
2. Rank by severity.
3. Propose fixes.

## Quality checks
- Findings have file and line.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Defensive work on authorised code only.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Check authorisation, injection, secrets and dependencies.
- Rank severity.
- Give a concrete fix.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/trailofbits/skills at commit `c8b882174a4a`
- https://github.com/getsentry/skills at commit `6bc9c0e69772`

