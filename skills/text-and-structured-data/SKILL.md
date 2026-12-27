---
name: text-and-structured-data
description: "Read, edit, convert and validate md, txt, rst, html, xml, json, yaml, toml, ini and jsonl."
metadata:
  category: files
  version: "1.0"
---

# Text And Structured Data

## Inputs
File and target format. Ask only for what is missing.

## Workflow
1. Detect encoding.
2. Parse with a real parser.
3. Change only what was asked.
4. Validate.
5. Write UTF-8 unless the source differs.

## Quality checks
- File parses again and the diff is minimal.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Disable external entities when parsing XML.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Validate against a schema when one exists.
- Preserve key order and encoding.
- Show the diff.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/jgm/pandoc (last scan: NOT SCANNED)
- https://github.com/microsoft/markitdown (last scan: NOT SCANNED)

More repositories and templates: the "Documents, PDF, spreadsheets and slides" section (sections/documents-and-office/README.md in the Sarathi repository).
