# Pattern: Structured Reasoning Summary

## Problem

Some prompt templates ask agents to expose full chain-of-thought. That is unnecessary for audit and can create privacy, safety, and implementation risks.

## Solution

Require a structured, concise reasoning summary instead of private chain-of-thought.

Recommended output:

- goal
- evidence used
- assumptions
- decision
- risk
- next action

## Rule

Audit needs evidence and decisions, not private hidden reasoning traces.

## Example

```markdown
## Decision Summary
Goal: validate release readiness.
Evidence: tests X/Y passed, security scan passed, no forbidden file changes.
Assumptions: staging matches production config.
Decision: conditional go.
Risk: observability dashboard not yet reviewed.
Next action: human release approval required.
```
