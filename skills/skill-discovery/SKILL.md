---
name: skill-discovery
description: "Find existing skills for a task and compare them. Use when no installed skill fits or the user asks which skill to use."
metadata:
  category: management
  version: "1.0"
---

# Skill Discovery

## Inputs
Task, platform, constraints. Ask only for what is missing.

## Workflow
1. Turn the task into search terms.
2. Search this repository first.
3. Then SOURCES.md, skills.sh and trusted GitHub owners.
4. Compare fit, license, maintenance and risk.
5. Return at most 3 with direct links.

## Quality checks
- Every link was opened or clearly marked unverified.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Recommend only. Do not install.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Search at least two places.
- Compare license, last change and scope in a table.
- Reject options you did not open.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/vercel-labs/skills at commit `cf40f6eb937e`
- https://github.com/VoltAgent/awesome-agent-skills at commit `ce4763dc3ae9`

