---
name: ai-ml-apps
description: "Build and evaluate AI applications, retrieval and data pipelines."
metadata:
  category: development
  version: "1.0"
---

# Ai Ml Apps

## Inputs
Task, data, budget. Ask only for what is missing.

## Workflow
1. Define success examples.
2. Start simple.
3. Evaluate.
4. Log failures.
5. Protect data.

## Quality checks
- Metrics come from real runs.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Ask before sending data to a model API.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Baseline first.
- Fixed evaluation set.
- Report cost and latency.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/langchain-ai/langchain-skills (last scan: CAUTION)
- https://github.com/huggingface/skills (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Software development" section (sections/software-and-web-development/README.md in the Sarathi repository).
