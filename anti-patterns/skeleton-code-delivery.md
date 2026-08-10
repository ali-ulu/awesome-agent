# Anti-Pattern: Skeleton Code Delivery

## Problem

An agent delivers incomplete code while presenting it as production-ready.

Common signs:

```text
TODO
FIXME
PLACEHOLDER
pass
...
NotImplementedError
mock response
coming soon
```

## Why it is dangerous

Skeleton code creates false progress. It may compile but fail at runtime or silently skip critical logic.

## Required control

- Block skeleton markers in production paths.
- Allow placeholders only in explicitly scoped tests/examples.
- Require a reviewer to approve any intentional placeholder.
- Run code quality guards before merge.

## Standard rule

```text
No placeholder may cross a release gate unless explicitly approved and documented.
```
