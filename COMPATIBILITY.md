# Platform compatibility (checked 2026-12-26)

No platform was tested by running a skill in it. Paths come from the sources listed.

| Agent | Project folder | User folder | Install | Source | Evidence |
|---|---|---|---|---|---|
| Claude Code | .claude/skills | ~/.claude/skills | /plugin marketplace add, or copy folders | https://code.claude.com/docs/en/skills | not independently verified |
| Claude apps | upload in settings | upload in settings | ZIP one skill folder | https://claude.com | not independently verified; availability depends on plan |
| OpenAI Codex | .agents/skills | ~/.agents/skills | copy folders | https://developers.openai.com/codex/skills | official page seen; it says descriptions may be omitted from the initial list from CLI 0.176.0 |
| Gemini CLI | .gemini/skills or .agents/skills | ~/.gemini/skills or ~/.agents/skills | gemini skills install <repo> --path skills/<name> | https://geminicli.com/docs/cli/skills/ | official page seen |
| GitHub Copilot | .github/skills, .claude/skills or .agents/skills | ~/.copilot/skills or ~/.agents/skills | copy folders; support depends on surface | https://docs.github.com/en/copilot/concepts/customizations/agent-skills | official pages seen |
| Cursor | .cursor/skills | ~/.cursor/skills | copy folders | https://github.com/vercel-labs/skills | third-party source only |
| Windsurf | .windsurf/skills (some sources say .devin/skills) | ~/.codeium/windsurf/skills | copy folders | https://github.com/vercel-labs/skills | third-party sources disagree; check official docs |
| Cline | .cline/skills | ~/.cline/skills | copy folders | https://github.com/cline/skills | vendor repository |
| OpenCode | .opencode/skills | ~/.config/opencode/skills | copy folders | https://github.com/vercel-labs/skills | third-party source only |
| Other agents | see its docs | see its docs | give it START_HERE.md and the chosen SKILL.md | https://agentskills.io/specification | fallback |

Portable base: SKILL.md folders. Host-specific features such as plugin manifests, tool permissions and hooks do not carry over.
