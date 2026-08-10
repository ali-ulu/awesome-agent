# Anti-Pattern: Silent Memory Write

## Problem

The agent writes to long-term memory without explicit admission, evidence, or user awareness.

## Risk

- False facts persist.
- Sensitive data is stored.
- Future agents inherit corrupted context.
- Audits cannot explain behavior changes.

## Correct pattern

Use Memory Admission Gate and store an admission receipt.
