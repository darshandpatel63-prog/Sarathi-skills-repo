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
