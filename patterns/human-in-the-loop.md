# Pattern: Human-in-the-Loop Gate

## Problem

Some actions are too risky to delegate fully to agents.

## Solution

Require human approval for:

```text
production deployment
database migration
destructive action
secret access
permission changes
security exception
legal/compliance acceptance
```

## Rule

Agents may recommend. Humans approve.
