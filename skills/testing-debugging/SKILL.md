---
name: testing-debugging
description: "Reproduce, diagnose and fix bugs; write unit to end-to-end tests."
metadata:
  category: development
  version: "1.0"
---

# Testing Debugging

## Inputs
Error, steps, code. Ask only for what is missing.

## Workflow
1. Reproduce.
2. Read the full error.
3. Isolate.
4. Fix the root cause.
5. Add a regression test.

## Quality checks
- Test fails before and passes after.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Use test data, not production.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Reproduce before fixing.
- Name the root cause.
- Add a failing-then-passing test.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/anthropics/skills/tree/main/skills/webapp-testing (last scan: CAUTION)
- https://github.com/obra/superpowers (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Software development" section (sections/software-and-web-development/README.md in the Sarathi repository).
