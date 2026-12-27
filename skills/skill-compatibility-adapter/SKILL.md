---
name: skill-compatibility-adapter
description: "Package a portable skill for a specific AI agent using its current official conventions."
metadata:
  category: management
  version: "1.0"
---

# Skill Compatibility Adapter

## Inputs
Skill, target agent. Ask only for what is missing.

## Workflow
1. Read the official docs for the agent.
2. Keep the canonical SKILL.md unchanged.
3. Put host files in adapters/.
4. Record status as verified, partial, planned or not-supported.

## Quality checks
- Verified only if loading was actually tested.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Do not invent folders or manifest fields.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Cite the official page for each path.
- Mark untested hosts.
- Keep one canonical SKILL.md.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/agentskills/agentskills (last scan: NOT SCANNED)
- https://github.com/openai/plugins (last scan: CAUTION)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
