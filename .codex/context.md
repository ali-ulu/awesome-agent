# GitHub Copilot / Codex Context for Awesome Agent SDLC

This directory contains GitHub Copilot/Codex-specific instructions and context for working with the Awesome Agent SDLC repository.

## Files

- `CODEX.md` - Primary instruction file for GitHub Copilot/Codex
- `context.md` - This file, provides overview and navigation

## How to Use

1. **Start Here**: Read this file for an overview
2. **Primary Instructions**: Follow `CODEX.md` for detailed guidance
3. **Canonical Source**: Always defer to `AGENTS.md` as the main repository instruction file

## Quick Navigation

| Need | File |
|------|------|
| Repository rules | `.cursor/rules/awesome-agent-sdlc.mdc` |
| Claude instructions | `.claude/CLAUDE_CODE.md` |
| Codex instructions | `.codex/CODEX.md` (this directory) |
| Gemini instructions | `GEMINI.md` |
| General agent instructions | `AGENTS.md` |

## Key Standards

- `STANDARD.md` - Core Agent SDLC standard
- `AGENT_WORKFORCE_STANDARD.md` - Workforce orchestration
- `A2A_HANDOFF_PROTOCOL.md` - Agent-to-Agent handoff
- `JUDGE_PROTOCOL.md` - Quality assurance protocol

## Validation Commands

```bash
# Full validation
python scripts/validate_repo.py

# Handoff validation
python scripts/validate_handoff.py examples/*.json

# Completion validation
python scripts/validate_completion.py examples/*.json

# Unit tests
python -m unittest discover -s tests
```

## Version Information

- Repository Standard: v1.0
- A2A Protocol: v1.0
- JUDGE Protocol: v1.0
- Maturity Model: v1.0
- Conformance Guide: v1.0

## Code Generation Tips

When using GitHub Copilot:

1. **Add context comments** before functions to guide suggestions
2. **Reference relevant files** in comments for better context
3. **Use type hints** to improve suggestion accuracy
4. **Write docstrings** to clarify intent

Example:
```python
# Validate handoff against A2A schema (see: schemas/handoff.schema.json)
# Return ValidationResult with errors list (see: tests/test_validation.py)
def validate_handoff(handoff: dict) -> ValidationResult:
    """Validate A2A handoff against JSON schema."""
    # Copilot will now suggest complete implementation
```
