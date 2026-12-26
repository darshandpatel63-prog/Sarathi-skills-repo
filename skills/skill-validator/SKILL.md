---
name: skill-validator
description: "Check skills against the Agent Skills format, links, scripts and risky patterns."
metadata:
  category: management
  version: "1.0"
---

# Skill Validator

## Inputs
Skill or library path. Ask only for what is missing.

## Workflow
1. Run scripts/validate_skills.py.
2. Run scripts/check_links.py.
3. Syntax-check bundled scripts.
4. Read flagged lines by hand.

## Quality checks
- Report errors and warnings separately.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- A clean scan is not proof of safety.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.
