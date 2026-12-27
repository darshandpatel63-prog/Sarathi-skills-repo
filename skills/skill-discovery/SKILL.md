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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/VoltAgent/awesome-agent-skills (last scan: NOT SCANNED)
- https://github.com/vercel-labs/skills (last scan: CAUTION)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
