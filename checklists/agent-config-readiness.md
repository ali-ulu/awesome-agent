# Agent Config Readiness Checklist

Use this checklist before letting coding agents work in a repository.

## Canonical Instructions

- [ ] `AGENTS.md` exists at repository root.
- [ ] `AGENTS.md` includes setup commands.
- [ ] `AGENTS.md` includes test commands.
- [ ] `AGENTS.md` includes no-skeleton-delivery rules.
- [ ] `AGENTS.md` includes completion report requirements.
- [ ] `AGENTS.md` includes human approval gates.

## Tool Adapters

- [ ] `CLAUDE.md` exists if Claude Code is used.
- [ ] `CLAUDE.md` imports `AGENTS.md` instead of duplicating policy.
- [ ] `.github/copilot-instructions.md` exists if GitHub Copilot is used.
- [ ] `.cursor/rules/*.mdc` exists if Cursor is used.
- [ ] `.gemini/settings.json` points to `AGENTS.md` if Gemini CLI is used.

## Drift Control

- [ ] Tool-specific adapters are thin.
- [ ] No conflicting rules exist across adapters.
- [ ] All adapters point back to the canonical policy.
- [ ] Agent instructions were reviewed after recent architecture/test workflow changes.

## Enforcement

- [ ] Validation scripts exist.
- [ ] Tests can be run locally or in CI.
- [ ] CI checks the repository contract.
- [ ] Completion reports are required for agent work.
