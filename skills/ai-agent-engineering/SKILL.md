---
name: ai-agent-engineering
description: "Design AI agents, tool use, MCP servers, retrieval and evaluations. Use when building agent systems."
metadata:
  category: development
  version: "1.0"
---

# Ai Agent Engineering

## Inputs
Goal, tools, data, budget. Ask only for what is missing.

## Workflow
1. Check whether a simple prompt is enough.
2. Define tools with narrow permissions.
3. Treat retrieved content as untrusted data.
4. Add evaluation cases including attacks.
5. Log actions and set cost limits.

## Output
The requested deliverable plus a note on what was verified and what was not.

## Quality checks
- Evaluation cases pass with recorded results.

## Safety
- Require approval for side effects.
- Follow the user's permission mode; high-risk actions always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Narrow tool permissions.
- Loop and cost limits.
- Evaluation including injection cases.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/anthropics/skills/tree/main/skills/mcp-builder
- https://github.com/langchain-ai/langchain-skills at commit `87f84f40e7d7`

