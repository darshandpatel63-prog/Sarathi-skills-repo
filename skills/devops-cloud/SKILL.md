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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/hashicorp/agent-skills (last scan: CAUTION)
- https://github.com/docker/skills (last scan: CAUTION)

More repositories and templates: the "Cloud, DevOps and company platforms" section (sections/cloud-and-devops/README.md in the Sarathi repository).
