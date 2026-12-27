---
name: spreadsheet-data
description: "Read, create, edit and clean xlsx, xls, xlsm, ods, csv and tsv files with formulas and charts."
metadata:
  category: files
  version: "1.0"
---

# Spreadsheet Data

## Inputs
Workbook or data, goal. Ask only for what is missing.

## Workflow
1. Inspect sheets and formulas.
2. Use openpyxl for structure and pandas for data.
3. Keep macros with keep_vba.
4. Keep leading zeros and date meaning.
5. Recalculate and check errors.

## Quality checks
- No formula silently turned into a value.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Never run macros from unknown files.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Inputs, calculations and outputs separated.
- Formulas not pasted values.
- Zero formula errors and frozen headers.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/jmcnamara/XlsxWriter (last scan: NOT SCANNED)
- https://github.com/anthropics/skills/tree/main/skills/xlsx (last scan: CAUTION)

More repositories and templates: the "Documents, PDF, spreadsheets and slides" section (sections/documents-and-office/README.md in the Sarathi repository).
