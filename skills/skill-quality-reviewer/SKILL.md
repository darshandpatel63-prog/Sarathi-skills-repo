---
name: skill-quality-reviewer
description: "Review a skill for clarity, trigger accuracy, correctness and output quality."
metadata:
  category: management
  version: "1.0"
---

# Skill Quality Reviewer

## Inputs
Skill and sample tasks. Ask only for what is missing.

## Workflow
1. Try requests that should and should not trigger it.
2. Run one realistic task.
3. Note vague or missing steps.
4. Suggest small edits.

## Quality checks
- Findings cite evidence.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Do not rewrite unrelated content.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Score trigger, steps, correctness and safety with evidence.
- Rewrite the weakest section.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/anthropics/skills/tree/main/skills/skill-creator

