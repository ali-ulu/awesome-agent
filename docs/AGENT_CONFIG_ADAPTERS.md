# Agent Configuration Adapters

This document explains how Awesome Agent SDLC uses repository-level agent instruction files without becoming vendor-specific.

## Canonical File

`AGENTS.md` is the canonical instruction file.

It contains the shared rules that all coding agents should follow when working in this repository or in downstream projects adopting this standard.

## Thin Compatibility Files

Different tools use different repository instruction files. To avoid duplication and drift, keep those files thin and point them back to `AGENTS.md`.

Recommended layout:

```text
AGENTS.md                         # canonical cross-tool instructions
CLAUDE.md                         # imports AGENTS.md
GEMINI.md                         # points Gemini users to AGENTS.md
.gemini/settings.json             # configures Gemini CLI to use AGENTS.md
.github/copilot-instructions.md   # thin Copilot adapter
.cursor/rules/*.mdc               # thin Cursor adapter
```

## Why This Matters

Agent SDLC requires agents to behave consistently across tools.

The standard should not depend on a single vendor or IDE. Tool-specific files should adapt to the tool, but the policy source of truth should remain `AGENTS.md`.

## Drift Control

Do not duplicate full policy text across every adapter file.

Instead:

- keep `AGENTS.md` canonical
- keep adapters short
- update templates when the canonical policy changes
- run repository validation after edits

## Recommended Adapter Strategy

| Tool family | File | Strategy |
|---|---|---|
| Cross-tool agents | `AGENTS.md` | Canonical source of truth |
| Claude Code | `CLAUDE.md` | `@AGENTS.md` import plus Claude-specific notes |
| Gemini CLI | `.gemini/settings.json` | Point context file to `AGENTS.md` |
| Gemini-specific docs | `GEMINI.md` | Thin compatibility note |
| GitHub Copilot | `.github/copilot-instructions.md` | Thin adapter referencing `AGENTS.md` |
| Cursor | `.cursor/rules/*.mdc` | Thin rule file referencing `AGENTS.md` |

## Downstream Project Advice

For projects adopting Awesome Agent SDLC:

1. Copy `templates/AGENTS_MD_TEMPLATE.md` to `AGENTS.md`.
2. Fill in project-specific setup, test, and guard commands.
3. Add thin adapters only for tools used by your team.
4. Keep the shortest effective instruction set; overly broad context files can reduce agent performance.
5. Treat all instruction files as living documentation and review them when architecture, tests, or workflows change.
