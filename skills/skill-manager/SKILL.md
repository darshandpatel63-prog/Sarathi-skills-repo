---
name: skill-manager
description: List, search, inspect, install, compare, update, disable, remove, roll back, validate and report Agent Skills. Use whenever the user wants to manage skills or when skills conflict.
metadata:
  category: management
  version: "2.0"
---

# Skill Manager

## Automated
Run `python scripts/skill_manager.py --dir <skills folder> <command>` from this skill folder. Needs Python 3.9+ and git for remote sources.

| Command | Effect |
|---|---|
| list, search TEXT | Show installed skills; search this library |
| inspect SOURCE --path P --ref COMMIT | Show files, license, dependency files and risk patterns |
| install ... --yes | Copy one skill and record source, commit and date |
| compare NAME, update NAME --yes | Diff against upstream; update with backup |
| disable, enable, remove, rollback NAME --yes | Reversible lifecycle actions |
| duplicates, validate, inventory, report | Checks and reports |

Without --yes, changing commands only preview.

## Manual (agent judgement)
Conflicting instructions, license interpretation, dependency safety and behavior testing are not automated. Pattern findings are hints, not a security audit.

## Rules
1. Read the inspect output and the files before asking to install.
2. Get explicit approval before adding --yes, and for anything destructive, external, paid, publishing or privacy-sensitive.
3. Never run scripts from a new skill without reading them.
4. Keep one of two conflicting skills active and tell the user.

## Folders
Claude Code .claude/skills; Codex, Gemini CLI, Copilot .agents/skills; see the repository file docs/platform-compatibility.md for others.

## Expert bar (must meet, or say which item was not met)
- Preview before change.
- Record source and commit.
- Confirm the result with list.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/vercel-labs/skills at commit `cf40f6eb937e`
- https://github.com/agentskills/agentskills at commit `83021e2be457`

