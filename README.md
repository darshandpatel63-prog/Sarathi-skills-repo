# Sarathi Skills

A portable library of AI-agent skills for developers, creators, students, researchers, educators and general users.

## Browse by section

[All sections](sections/README.md): images, video, audio, design, documents, development, mobile, games, cloud, security, AI agents, writing and business.

**Start:** give your agent this repository and say "Read START_HERE.md and follow it."

- [Start here and permission modes](START_HERE.md)
- [Skill catalog](CATALOG.md)
- [Platform compatibility](COMPATIBILITY.md)
- [Skill manager guide](SKILL_MANAGER_GUIDE.md)
- [File formats](docs/file-format-matrix.md)
- [Languages](skills/programming-languages/references/languages.md)
- [External repositories with descriptions](SOURCES.md)
- [Using with any AI](docs/using-with-any-ai.md)
- [Motion graphics](skills/motion-graphics/SKILL.md)
- [AI security handover](HANDOVER.md)
- [Getting started](docs/getting-started.md)
- [License](LICENSE.md), [Notice](NOTICE), [Privacy](PRIVACY.md), [Terms](TERMS.md), [Security](SECURITY.md)

## Claude Code
```
/plugin marketplace add darshandpatel63-prog/Sarathi-skills-repo
/plugin install sarathi@sarathi-skills
```
Claude apps: upload one skill folder as a ZIP in the skill settings.

## Maintain
```
python scripts/validate_skills.py
python scripts/build_sections.py
python scripts/build_catalog.py
python scripts/check_links.py
python scripts/check_external_links.py
python -m unittest discover tests
```
Scripts need PyYAML; tests need python-docx, openpyxl, python-pptx, pypdf and reportlab.

## Honest limits
Skills are instructions; they do not add abilities the host app lacks. Behavior was not tested on any host. External sources are not audited.
