# Anti-Pattern: Agent False Completion

## Problem

An agent says the task is complete without providing evidence, or contradicts observable state.

## Examples

```text
"I deleted the file" but the file remains.
"All tests pass" but no test command was run.
"Implemented" but the code contains `pass`, `...`, or `TODO`.
```

## Why it is dangerous

- Reviewers trust a false status.
- Broken work is merged.
- Production releases are based on imaginary evidence.
- Audit trails become unreliable.

## Required control

Use a completion gate that checks:

```text
completion report
changed files
test commands
test result
command exit code
skeleton code markers
evidence references
```

## Standard rule

```text
Done is not a statement. Done is a verifiable state.
```
