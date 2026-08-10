# Claude Code Instructions for Awesome Agent SDLC

## Primary Directive

**Always read and follow `AGENTS.md` as the canonical repository instruction file.**

This file provides Claude-specific guidance for working with this repository.

## Repository Overview

This repository implements the **Awesome Agent SDLC** - a comprehensive standard for AI agent development, handoff protocols, workforce management, and quality assurance.

## Core Principles

1. **Standards-First**: All work must comply with the Agent SDLC standards defined in this repo
2. **No Skeleton Code**: Never deliver incomplete implementations unless explicitly requested
3. **Evidence-Based Completion**: Always provide validation evidence when claiming work is complete
4. **Vendor-Neutral**: Keep all standards and implementations vendor-neutral
5. **Test Before Commit**: Run validation scripts before reporting completion

## Required Workflow

### For Code/Protocol Changes

```bash
# 1. Validate entire repository
python scripts/validate_repo.py

# 2. Validate handoff examples (if modified)
python scripts/validate_handoff.py examples/a2a-handoff-example.json

# 3. Validate completion reports (if modified)
python scripts/validate_completion.py examples/completion-report-example.json

# 4. Run unit tests
python -m unittest discover -s tests
```

### For Documentation Changes

```bash
# Validate repository structure
python scripts/validate_repo.py
```

## Completion Report Format

When claiming work is complete, always include:

```markdown
## Completion Report

### What was done
- [List of changes]

### Validation results
```bash
$ python scripts/validate_repo.py
[Output showing PASS]
```

### Files modified
- `path/to/file1.md`
- `path/to/file2.py`

### Evidence
- Screenshot/output of passing tests
- Links to modified files
```

## Plan Mode Triggers

Use plan mode for:
- Multi-file changes (>3 files)
- Protocol/engine modifications
- Schema changes
- Guard implementation changes
- Breaking changes to standards
- New feature additions

## Key Files Reference

| File | Purpose |
|------|---------|
| `AGENTS.md` | Canonical repository instructions |
| `STANDARD.md` | Core Agent SDLC standard |
| `AGENT_WORKFORCE_STANDARD.md` | Workforce orchestration standard |
| `A2A_HANDOFF_PROTOCOL.md` | Agent-to-Agent handoff protocol |
| `JUDGE_PROTOCOL.md` | Quality assurance & decision protocol |
| `MATURITY_MODEL.md` | Maturity levels & assessment |
| `CONFORMANCE.md` | Conformance certification guide |
| `scripts/validate_repo.py` | Repository validation script |
| `schemas/` | JSON Schema definitions |

## Common Tasks

### Adding a New Standard
1. Create markdown file following existing template
2. Add version header (v1.0)
3. Update README.md table of contents
4. Run `python scripts/validate_repo.py`
5. Add to CHANGELOG.md

### Modifying Protocols
1. Update version number (minor/major bump)
2. Update CHANGELOG.md
3. Update dependent documentation
4. Run all validation scripts
5. Update examples if schema changed

### Adding Examples
1. Create JSON file in `examples/`
2. Validate against schema: `python scripts/validate_handoff.py your-example.json`
3. Add reference in README.md
4. Document in examples/README.md

## Anti-Patterns to Avoid

❌ Don't:
- Leave TODO/FIXME/pass/NotImplementedError without explicit request
- Modify standards without running validation
- Commit without test evidence
- Create vendor-specific implementations
- Break backward compatibility without major version bump

✅ Do:
- Run validation before every commit
- Provide concrete evidence of completion
- Follow existing file structure patterns
- Keep documentation synchronized with code
- Use semantic versioning

## Tools & Commands

### Makefile Targets
```bash
make validate        # Run all validations
make test            # Run unit tests
make lint            # Run linter (if configured)
make clean           # Clean build artifacts
make help            # Show all targets
```

### Direct Script Access
```bash
python scripts/validate_repo.py --level 3  # Validate for maturity level 3
python scripts/validate_handoff.py --verbose examples/*.json
```

## Communication Style

- Be concise but thorough
- Include command outputs as evidence
- Use code blocks for commands and outputs
- Link to relevant documentation sections
- Highlight breaking changes prominently

## Security Notes

- Never commit secrets or API keys
- Follow SECURITY.md for vulnerability disclosures
- Validate all user inputs in scripts
- Keep dependencies minimal and audited

## Getting Help

- Check `docs/` for detailed guides
- Review `patterns/` for implementation examples
- Study `anti-patterns/` to avoid common mistakes
- Run `python scripts/validate_repo.py --help` for validation options

---

**Remember**: This repository is a living standard. Every contribution should improve clarity, correctness, and usability for both human developers and AI agents.
