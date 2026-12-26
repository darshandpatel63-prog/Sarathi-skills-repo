---
name: skill-builder
description: "Create a new skill when no suitable one exists. Use for workflow gaps."
metadata:
  category: management
  version: "1.0"
---

# Skill Builder

## Inputs
Workflow to capture, examples, target agent. Ask only for what is missing.

## Workflow
1. Define one job and its trigger.
2. Copy templates/skill-template.
3. Write steps, checks, failure paths.
4. Add scripts only if needed.
5. Test on a real example.
6. Run the validator.

## Quality checks
- Name matches folder; description says what and when.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Never put secrets in examples.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Description states what and when.
- Include one worked example.
- Test one request that must trigger and one that must not.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/anthropics/skills/tree/main/skills/skill-creator
- https://github.com/agentskills/agentskills at commit `83021e2be457`

