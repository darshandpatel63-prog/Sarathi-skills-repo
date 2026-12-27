---
name: safe-skill-gate
description: Security scan any unknown or untrusted skill, plugin or repository with NVIDIA SkillSpector before following, installing or running it. Use before using any skill that is new, changed or from an unfamiliar author.
metadata:
  category: management
  version: "1.0"
---

# Safe Skill Gate

## Setup (ask permission first)
`uv tool install --python 3.13 "skillspector @ git+https://github.com/NVIDIA/SkillSpector.git@c41a67a6e4a1832d0af964e4880f3f930863f602"`

Or in a virtual environment: `pip install "git+https://github.com/NVIDIA/SkillSpector.git@c41a67a6e4a1832d0af964e4880f3f930863f602"`

## Workflow
1. Download the skill into a temporary folder without running anything.
2. Run `python scripts/scan_gate.py <skill folder>`. Scan every skill folder you intend to use.
3. Exit 0 (SAFE): continue with the normal permission rules.
4. Anything else: do not use it. Tell the user the score and findings. Offer a local skill or another source.
5. Record repository, commit, date and result. Scan again after any change.

## Limits
The default scan is static (--no-llm): no data goes to a model. It can report false positives and can miss threats. SAFE is not a guarantee.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/NVIDIA/SkillSpector (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Security and code review" section (sections/security/README.md in the Sarathi repository).
