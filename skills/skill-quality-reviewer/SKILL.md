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
