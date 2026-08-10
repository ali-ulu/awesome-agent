# Self-Correction / Reflexion Prompt Template

Use this template when an agent action fails, a test fails, a tool returns an error, or a reviewer rejects a result.

```markdown
# PREVIOUS STATE
Original goal:
{{ORIGINAL_GOAL}}

Action taken:
{{ACTION_TAKEN}}

Observed result or error:
{{OBSERVATION_OR_ERROR}}

Changed files or artifacts:
{{CHANGED_ARTIFACTS}}

Tests run:
{{TESTS_RUN}}

# EVALUATION
Determine whether the result satisfies the original goal.

Classify the failure:
- missing_context
- wrong_input
- wrong_tool
- tool_failure
- implementation_error
- test_failure
- policy_violation
- scope_violation
- security_risk
- unknown

# CORRECTION RULES
1. Do not hide the failure.
2. Do not weaken or delete tests just to pass.
3. Do not broaden the scope to work around the failure.
4. Do not retry indefinitely. Respect `{{MAX_RETRY_LIMIT}}`.
5. If correction requires forbidden files, secrets, production access, deployment, database migration, or destructive action, stop and escalate.
6. If the cause is uncertain after allowed retries, produce a handoff instead of improvising.

# OUTPUT FORMAT

## Failure Classification

## Root Cause Summary

## Correction Plan

## Required Changes

## Required Tests

## Escalation Required?
Yes/No, with reason.

## Next Action
retry / handoff / escalate / rollback
```
