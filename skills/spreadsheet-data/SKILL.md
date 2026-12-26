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


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/anthropics/skills/tree/main/skills/xlsx
- https://github.com/jmcnamara/XlsxWriter at commit `6cb4444f8b38`

