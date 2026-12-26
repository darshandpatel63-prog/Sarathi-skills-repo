---
name: ebooks-publishing
description: "Prepare epub, LaTeX, Typst and print-ready publications."
metadata:
  category: files
  version: "1.0"
---

# Ebooks Publishing

## Inputs
Manuscript, target format. Ask only for what is missing.

## Workflow
1. Keep one source.
2. Structure chapters and metadata.
3. Build with pandoc or a TeX engine.
4. Check links, fonts and table of contents.

## Quality checks
- Build log has no errors.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Do not remove DRM.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Run epubcheck or a clean TeX build.
- Complete metadata.
- Working table of contents.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/jgm/pandoc at commit `e83b819e210a`
- https://github.com/quarto-dev/quarto-cli at commit `37ceb0860159`

