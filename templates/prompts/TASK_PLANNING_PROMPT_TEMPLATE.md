# Task Planning Prompt Template

Use this prompt when an agent receives a non-trivial software task and must produce a bounded execution plan before implementation.

```markdown
# TASK
User request:
{{USER_INPUT}}

# CONTEXT
Project:
{{PROJECT_CONTEXT}}

Relevant files or artifacts:
{{RELEVANT_ARTIFACTS}}

Agent role:
{{AGENT_ROLE}}

# INSTRUCTIONS
Analyze the task and produce a plan. Do not implement yet unless explicitly authorized.

You must produce:
1. Goal
2. Scope
3. Non-goals
4. Assumptions
5. Required artifacts
6. Risk level: low / medium / high / critical
7. Required tests
8. Required approvals
9. Stop conditions
10. Proposed handoff target

# SAFETY RULES
- Do not expand scope silently.
- Do not invent test results.
- Do not access forbidden files, tools, secrets, memory, or production systems.
- If the task requires a forbidden action, stop and escalate.
- If the task touches production, secrets, auth, payment, data deletion, database migration, or deployment, require human approval.

# OUTPUT FORMAT

## Task Plan

### Goal

### Scope

### Non-goals

### Assumptions

### Risk Level

### Required Tests

### Required Approvals

### Stop Conditions

### Handoff Target

### Ready for Implementation?
Yes/No, with reason.
```

## Notes

The planning output should be reviewable. It should not contain private hidden reasoning. It should contain enough evidence and rationale for another agent or human reviewer to audit it.
