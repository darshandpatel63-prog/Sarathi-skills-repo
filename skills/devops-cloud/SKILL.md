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
