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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/anthropics/skills/tree/main/skills/mcp-builder (last scan: CAUTION)
- https://github.com/langchain-ai/langchain-skills (last scan: CAUTION)

More repositories and templates: the "AI agents and skill management" section (sections/ai-agents-and-skills/README.md in the Sarathi repository).
