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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/getsentry/skills (last scan: CAUTION)
- https://github.com/trailofbits/skills (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Security and code review" section (sections/security/README.md in the Sarathi repository).
