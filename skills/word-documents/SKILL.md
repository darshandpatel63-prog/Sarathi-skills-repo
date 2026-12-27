---
name: word-documents
description: "Read, create, edit and convert docx, doc, odt and rtf documents, including reports, resumes and contracts."
metadata:
  category: files
  version: "1.0"
---

# Word Documents

## Inputs
Document or requirements. Ask only for what is missing.

## Workflow
1. Read with pandoc or python-docx.
2. Convert legacy formats with LibreOffice.
3. Keep existing styles when editing.
4. Use real headings and lists.
5. Reopen and render.

## Quality checks
- Styles, tables and images preserved.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Legal text is drafting help, not legal advice.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Use heading styles, not manual bold.
- Tables need header rows.
- No empty-paragraph spacing.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/python-openxml/python-docx (last scan: NOT SCANNED)
- https://github.com/anthropics/skills/tree/main/skills/docx (last scan: CAUTION)

More repositories and templates: the "Documents, PDF, spreadsheets and slides" section (sections/documents-and-office/README.md in the Sarathi repository).
