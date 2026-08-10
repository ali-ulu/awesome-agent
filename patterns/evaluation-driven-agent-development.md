# Pattern: Evaluation-Driven Agent Development

## Problem

Agent behavior can change when prompts, models, tools, memory, retrieval, or policies change. Traditional unit tests are not enough.

## Solution

Treat evaluation datasets and safety scenarios as first-class development artifacts.

Every non-trivial agent change should include:

- golden dataset updates when behavior changes
- regression evals
- adversarial evals
- tool-use evals
- human review for high-risk tasks
- production monitoring after rollout

## Minimum Eval Set

- normal user scenarios
- edge cases
- failure cases
- tool failures
- prompt injection attempts
- privacy-sensitive cases
- unsupported request cases

## Gate

No agent release should proceed without passing the required evaluation threshold.
