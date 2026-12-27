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

## Expert bar (must meet, or say which item was not met)
- Parameterised queries.
- Index for the query plan.
- Reversible migration.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/supabase/agent-skills (last scan: DO_NOT_INSTALL)
- https://github.com/neondatabase/agent-skills (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Software development" section (sections/software-and-web-development/README.md in the Sarathi repository).
