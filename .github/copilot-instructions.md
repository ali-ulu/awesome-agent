# GitHub Copilot Instructions

Follow `AGENTS.md` as the canonical repository instruction file.

Repository rules:

- Prefer small, scoped changes.
- Do not introduce incomplete implementation.
- Do not claim tests passed unless they were run.
- Keep the core standard vendor-neutral.
- For code changes, preserve validation scripts and unit tests.
- For protocol changes, update schemas, examples, tests, and documentation together.

Before suggesting completion, verify:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests
```
