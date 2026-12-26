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
