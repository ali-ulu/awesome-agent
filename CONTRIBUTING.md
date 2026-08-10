# Contributing

Thank you for contributing to Awesome Agent SDLC.

Before opening a pull request, keep changes focused and make sure the repository still passes its validation checks.

## Contribution Types

You can contribute:

- patterns
- anti-patterns
- checklists
- templates
- schemas
- examples
- references
- implementation notes

---

## Rules

```text
1. Keep it vendor-neutral.
2. Avoid unsupported "best/first/only" claims.
3. Prefer practical controls over abstract advice.
4. Include problem, risk, solution, and example for patterns.
5. Include why it is dangerous for anti-patterns.
6. Security recommendations should fail closed.
7. Do not promote auto-merge as the default.
8. Do not treat prompts as security boundaries.
```

## Validation

Run the same checks the repository uses in CI:

```bash
python scripts/validate_repo.py
python scripts/validate_handoff.py examples/a2a-handoff-example.json
python scripts/validate_completion.py examples/completion-report-example.json
python -m unittest discover -s tests
```

## Pull Requests

- Explain what changed and why.
- Link the relevant standard, guard, schema, or example when possible.
- Include tests or validation evidence for behavior changes.
- Keep unrelated cleanup out of the same pull request.

---

## Pattern Format

```markdown
# Pattern Name

## Problem

## Risk

## Solution

## Example

## Related Controls
```

---

## Anti-Pattern Format

```markdown
# Anti-Pattern Name

## Problem

## Why It Is Dangerous

## Safer Alternative

## Detection
```
