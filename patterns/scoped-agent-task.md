# Pattern: Scoped Agent Task

## Problem

Agents given broad tasks often change unrelated files, introduce hidden behavior, or perform unsafe actions.

## Risk

Unbounded tasks create unreviewable diffs and unclear accountability.

## Solution

Every task must define:

```text
goal
scope
non-goals
allowed files
forbidden files
acceptance criteria
stop conditions
```

## Example

Bad:

```text
Fix the project.
```

Good:

```text
Fix password reset token expiry validation in src/auth/reset.ts.
Do not touch billing, deployment, or database schema.
Add regression test.
```
