# Prompt Template Index

This directory contains reusable prompt templates for governed software-development agents.

## Templates

| Template | Purpose |
|---|---|
| `prompts/SYSTEM_PROMPT_TEMPLATE.md` | Agent constitution: role, mission, security boundaries, tool policy, output format. |
| `prompts/TASK_PLANNING_PROMPT_TEMPLATE.md` | Turns a request into a scoped task plan before implementation. |
| `prompts/SELF_CORRECTION_PROMPT_TEMPLATE.md` | Handles failed actions, rejected reviews, tool errors, and retries. |

## Required Rule

Prompt templates are not a security boundary by themselves. They must be paired with:

- tool permissions
- file boundaries
- policy gates
- human approvals
- audit receipts
- test and review evidence

See `anti-patterns/prompt-only-security.md`.
