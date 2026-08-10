# Anti-Pattern: Duplicated Agent Instructions

## Problem

A repository copies the full agent policy into `AGENTS.md`, `CLAUDE.md`, Cursor rules, Copilot instructions, and Gemini files.

Over time, these files drift apart.

## Risks

- agents follow conflicting rules
- security policy weakens in one tool
- completion requirements differ across agents
- maintenance becomes expensive
- users cannot tell which file is authoritative

## Better Pattern

Use `AGENTS.md` as the canonical source and keep tool-specific files thin.

```text
CLAUDE.md -> @AGENTS.md
Gemini -> configure context file to AGENTS.md
Copilot/Cursor -> short adapter referencing AGENTS.md
```

## Core Rule

Do not duplicate policy. Reference it.
