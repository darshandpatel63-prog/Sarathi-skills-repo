---
name: devops-cloud
description: "CI/CD, containers, infrastructure as code, deployment and incidents."
metadata:
  category: development
  version: "1.0"
---

# Devops Cloud

## Inputs
Project and environment. Ask only for what is missing.

## Workflow
1. Identify the environment.
2. Show the plan or dry run.
3. Get approval.
4. Apply.
5. Verify health.
6. Keep a rollback.

## Quality checks
- Rollback is documented.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Deploys and paid resources always need approval.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Plan or dry run first.
- Least privilege.
- Health check and rollback command.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/hashicorp/agent-skills at commit `5e30fa5c867b`
- https://github.com/docker/skills at commit `80c327c9d230`

