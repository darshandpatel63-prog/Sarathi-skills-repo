---
name: skill-manager
description: List, install, update, remove, audit and troubleshoot agent skills for Claude, Codex, Gemini CLI, Cursor, Copilot and other agents. Use whenever the user wants to manage skills or when two skills conflict.
---

# Skill manager

## Folders (confirm in the agent's current docs)
| Agent | Project folder | User folder |
|---|---|---|
| Claude Code | .claude/skills | ~/.claude/skills |
| Codex, Gemini CLI | .agents/skills | ~/.agents/skills |
| Cursor | .cursor/skills | ~/.cursor/skills |
| GitHub Copilot | .github/skills | agent specific |

Chat apps: upload one skill folder as a ZIP in the app's skill settings, if the app supports it.

## Actions (each change needs the user's permission)
- List: show name, source, commit, what it is for.
- Install: one skill, not a whole collection. Read SKILL.md and scripts first. `npx skills add owner/repo` works for many agents.
- Record: keep `skills-installed.md` with name, repo, commit, date, folder.
- Update: show the diff from the recorded commit, then ask.
- Remove: delete only that skill's folder and its record.
- Audit: flag shell piping, secret access, uploads, deletes, paid APIs, licence limits.
- Conflicts: if two skills give different instructions, keep one active and tell the user.
