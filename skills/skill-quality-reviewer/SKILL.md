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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/anthropics/skills/tree/main/skills/skill-creator (last scan: CAUTION)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
