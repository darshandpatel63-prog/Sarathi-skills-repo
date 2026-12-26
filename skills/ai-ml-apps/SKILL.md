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


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/huggingface/skills at commit `a36995947892`
- https://github.com/langchain-ai/langchain-skills at commit `87f84f40e7d7`

