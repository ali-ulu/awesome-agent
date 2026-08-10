# Pattern: Canonical Agent Instructions

## Problem

Different coding agents use different instruction files. If every tool gets a separate full policy file, the repository quickly develops instruction drift.

## Solution

Use one canonical `AGENTS.md` file and keep tool-specific files as thin adapters.

## Canonical Source

```text
AGENTS.md
```

## Thin Adapters

```text
CLAUDE.md
GEMINI.md
.gemini/settings.json
.github/copilot-instructions.md
.cursor/rules/*.mdc
```

## Benefits

- vendor-neutral policy
- less duplicated text
- lower risk of contradictory instructions
- easier maintenance
- clearer onboarding for agents and humans

## Rule

The canonical policy should live in one place. Tool-specific files should adapt, not redefine.
