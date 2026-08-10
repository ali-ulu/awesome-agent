# Pattern: Clean Clone Release

## Problem

A local developer/agent environment can hide uncommitted files, cached dependencies, or accidental artifacts.

## Solution

Before release, validate from a clean checkout.

Minimum:

```bash
git clone <repo> clean-release-check
cd clean-release-check
install dependencies
run full test suite
run targeted tests
run build
run smoke tests
```

## Rule

Local success is not release evidence. Clean environment success is release evidence.
