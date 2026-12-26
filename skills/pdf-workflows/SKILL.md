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


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/anthropics/skills/tree/main/skills/pdf
- https://github.com/py-pdf/pypdf at commit `4b6ca7cbc4ff`

