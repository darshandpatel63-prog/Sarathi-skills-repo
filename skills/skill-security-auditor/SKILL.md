---
name: skill-security-auditor
description: "Audit skills and dependencies for prompt injection, unsafe commands, secret access and data exfiltration."
metadata:
  category: management
  version: "1.0"
---

# Skill Security Auditor

## Inputs
Skill folder. Ask only for what is missing.

## Workflow
1. Read every instruction and script.
2. Look for shell piping, hidden text, secret reads, uploads, deletes, installers.
3. Check dependencies.
4. Rate low, medium or high risk.

## Quality checks
- Each finding has file and line.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Do not run suspicious code.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Trace every network and file-write call.
- Check install hooks.
- Report severity with file and line.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/trailofbits/skills (last scan: DO_NOT_INSTALL)
- https://github.com/semgrep/skills (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Security and code review" section (sections/security/README.md in the Sarathi repository).
