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
