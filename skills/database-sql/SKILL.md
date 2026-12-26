---
name: database-sql
description: "Design schemas, write queries and migrate databases."
metadata:
  category: development
  version: "1.0"
---

# Database Sql

## Inputs
Schema, dialect, goal. Ask only for what is missing.

## Workflow
1. Confirm dialect.
2. Inspect schema.
3. Write parameterised queries.
4. Test on a copy.
5. Back up before migration.

## Quality checks
- Row counts verified.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Never run DELETE or DROP without approval.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.
