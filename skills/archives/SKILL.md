---
name: archives
description: "List, extract, create and check zip, tar and gz archives safely."
metadata:
  category: files
  version: "1.0"
---

# Archives

## Inputs
Archive or files. Ask only for what is missing.

## Workflow
1. List contents first.
2. Reject paths that escape the folder.
3. Check total size.
4. Extract to a new folder.

## Quality checks
- File list matches expectation.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Never execute extracted files without permission.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- List before extracting.
- Reject absolute and parent paths.
- Verify checksums.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.

More repositories and templates: the "Documents, PDF, spreadsheets and slides" section (sections/documents-and-office/README.md in the Sarathi repository).
