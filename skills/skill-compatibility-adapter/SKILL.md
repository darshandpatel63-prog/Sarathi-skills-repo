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


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/agentskills/agentskills at commit `83021e2be457`
- https://github.com/openai/plugins at commit `e9ae26d8afef`

