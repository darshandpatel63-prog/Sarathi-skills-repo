# Skill manager guide

```
M=skills/skill-manager/scripts/skill_manager.py
python $M --dir .claude/skills inspect skills/pdf-workflows
python $M --dir .claude/skills install skills/pdf-workflows --yes
python $M --dir .claude/skills list
python $M --dir .claude/skills report
python $M --dir .claude/skills remove pdf-workflows --yes
python $M --dir .claude/skills rollback pdf-workflows --yes
```
Records are written beside the skills folder: skills-installed.json, SKILL_CHANGELOG.md, skills-backup/ and skills-disabled/.

Automated: the commands above plus search, compare, update, disable, enable, duplicates, validate and inventory.
Manual: license review, instruction conflicts, dependency audit and behavior testing.
