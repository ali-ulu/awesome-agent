# Anti-Pattern: Dirty Root Development

## Problem

Agents operate in a repository with unrelated uncommitted changes or generated runtime artifacts.

## Risk

- Unrelated files are accidentally staged.
- Tests pass due to local artifacts.
- Release evidence is not reproducible.

## Correct pattern

Use isolated branch, clean status, scoped staging, and clean clone release checks.
