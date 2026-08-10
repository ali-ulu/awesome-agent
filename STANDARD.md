# Agent SDLC Standard

Version: `v0.1-draft`

## 1. Purpose

The Agent SDLC Standard defines a practical lifecycle for building software with AI agents safely.

It extends traditional software development lifecycle practices with agent-specific controls:

- scoped tasks
- tool permissions
- memory admission
- evidence-based review
- approval gates
- audit receipts
- deterministic handoff checks

The goal is not to slow agents down.

The goal is to make agent speed safe, reviewable, and auditable.

---

## 2. Scope

This standard applies to any software project where AI agents participate in one or more of the following activities:

- planning
- requirements analysis
- architecture
- code generation
- code modification
- testing
- review
- security analysis
- documentation
- release preparation
- deployment
- monitoring
- incident response
- memory management
- tool execution

---

## 3. The Agent SDLC Lifecycle

```text
1. Define
2. Design
3. Constrain
4. Implement
5. Test
6. Review
7. Approve
8. Release
9. Observe
10. Audit
11. Improve
```

---

## 4. Phase 1 — Define

### Objective

Convert a human request, issue, ticket, or business goal into a clear and bounded agent task.

### Required Inputs

- human request
- business context
- repository context
- risk level
- expected outcome

### Required Outputs

- `task_id`
- problem statement
- scope
- non-goals
- acceptance criteria
- risk level
- required tests
- stop conditions

### Quality Gate

A task is ready only if:

```text
- the goal is clear
- acceptance criteria are testable
- allowed files or components are known
- non-goals are explicit
- risk level is assigned
- stop conditions are defined
```

---

## 5. Phase 2 — Design

### Objective

Define how the work should be implemented before the agent changes code.

### Required Outputs

- design note
- architecture decision record when needed
- module boundaries
- data flow
- API or interface contract
- migration plan when needed
- security considerations

### Quality Gate

Design is ready only if:

```text
- it maps to the original task
- it does not expand scope silently
- it identifies affected modules
- it describes rollback risks
- it documents security-sensitive changes
```

---

## 6. Phase 3 — Constrain

### Objective

Define what the agent may and may not do.

### Required Controls

- allowed paths
- forbidden paths
- allowed tools
- forbidden tools
- shell command policy
- network policy
- secret access policy
- dependency modification policy
- database migration policy
- memory write policy

### Default Rule

```text
Deny by default.
Allow only what the task requires.
```

---

## 7. Phase 4 — Implement

### Objective

The implementation agent changes code only inside the approved scope.

### Rules

```text
- keep the diff small
- do not perform broad refactors
- do not touch unrelated files
- do not change release metadata unless assigned
- do not commit runtime artifacts
- do not access secrets
- do not deploy
- do not auto-merge
```

### Required Output

- changed file list
- implementation summary
- tests added or modified
- known limitations
- handoff package

---

## 8. Phase 5 — Test

### Objective

Verify both intended behavior and safe failure behavior.

### Required Test Types

For non-trivial changes:

```text
- unit test
- integration test when components interact
- regression test for bug fixes
- security test for permission/auth/data/tool changes
- smoke test for user-visible flows
```

### Bug Fix Rule

```text
1. Write a failing regression test.
2. Confirm it fails.
3. Implement the fix.
4. Confirm it passes.
5. Run relevant regression suite.
```

---

## 9. Phase 6 — Review

### Objective

Review whether the agent respected scope, quality, safety, and evidence requirements.

### Review Checklist

```text
- Does the diff match the task?
- Are there unrelated changes?
- Are tests meaningful?
- Did any test get weakened?
- Are secrets or artifacts committed?
- Are new permissions introduced?
- Are failure modes handled?
- Is rollback possible?
- Is documentation updated if needed?
```

### Rule

The implementation agent must not be the only reviewer of its own work.

---

## 10. Phase 7 — Approve

### Objective

Require explicit approval for risk-bearing transitions.

### Human Approval Required For

```text
- production deployment
- database migration
- destructive file or data operations
- secret access
- permission model change
- security exception
- compliance exception
- auto-merge policy change
- release tagging
```

---

## 11. Phase 8 — Release

### Objective

Release only from a clean and reproducible environment.

### Minimum Release Gate

```text
- clean clone or clean CI environment
- dependency install succeeds
- full test suite passes
- targeted tests pass
- security scan passes or risk accepted
- build succeeds
- migration tested when applicable
- smoke test passes
- release notes prepared
- rollback plan prepared
- monitoring ready
```

---

## 12. Phase 9 — Observe

### Objective

Monitor live behavior after release.

### Minimum Metrics

```text
- error rate
- latency
- failed agent actions
- blocked actions
- approval queue time
- tool call failure rate
- security events
- drift or behavior anomalies when AI behavior is involved
```

---

## 13. Phase 10 — Audit

### Objective

Make serious agent actions reconstructable.

### Every serious action should answer:

```text
Who initiated it?
Which agent performed it?
What was changed?
Which tools were used?
Which files changed?
Which tests ran?
Who approved it?
What evidence supports the decision?
How can it be rolled back?
```

---

## 14. Phase 11 — Improve

### Objective

Convert failures, near misses, and review findings into permanent improvement.

### Improvement Outputs

- new regression tests
- stricter tool policies
- updated templates
- updated schemas
- improved stop conditions
- updated checklists
- better documentation

---

## 15. Global Definition of Done

An agent-executed task is done only when:

```text
- goal is met
- scope is respected
- changed files are reported
- tests are run
- review is completed
- security is checked when needed
- known issues are documented
- approvals are recorded when needed
- rollback path exists when needed
- audit evidence exists for high-risk work
```

---

## 16. Core Rule

```text
Agent speed is not engineering quality.

Engineering quality requires:
scope → design → evidence → review → approval → audit.
```
