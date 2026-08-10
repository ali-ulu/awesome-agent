# Anti-Pattern: Raw Chain-of-Thought Logging

## Problem

A system requires agents to output or store full hidden chain-of-thought for every action.

## Why It Is Dangerous

- It can expose sensitive internal reasoning or private data.
- It encourages over-logging.
- It may leak implementation details that are not needed for audit.
- It can distract reviewers from evidence, tests, and decisions.

## Better Pattern

Use structured reasoning summaries, evidence records, tool-call logs, test results, and audit receipts.

See `patterns/structured-reasoning-summary.md`.
