---
name: pdf-workflows
description: "Read, create, merge, split, fill, OCR, redact and validate PDF files."
metadata:
  category: files
  version: "1.0"
---

# Pdf Workflows

## Inputs
PDF or source content, goal. Ask only for what is missing.

## Workflow
1. Detect text, scanned or form PDF.
2. Extract with pdfplumber or pypdf.
3. OCR scans with tesseract.
4. Create with reportlab.
5. Save a new file.
6. Render pages to check.

## Quality checks
- Page count, text and layout verified.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- True redaction removes the data, not just covers it.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Render pages to images and inspect.
- Embed fonts.
- Check reading order and bookmarks for long files.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/py-pdf/pypdf (last scan: NOT SCANNED)
- https://github.com/anthropics/skills/tree/main/skills/pdf (last scan: CAUTION)

More repositories and templates: the "Documents, PDF, spreadsheets and slides" section (sections/documents-and-office/README.md in the Sarathi repository).
