# Agent Workforce Standard

Version: `v0.1-draft`

## 1. Purpose

The Agent Workforce Standard defines standard AI-agent roles, responsibilities, permissions, handoffs, and separation-of-duty rules for software development.

AI agents should not operate as one unlimited super-agent.

A safe agentic software team separates responsibilities.

> One agent should not plan, implement, test, approve, and release the same change alone.

---

## 2. Standard Agent Team

A recommended serious software project uses the following roles:

```text
1. Human Owner
2. Planner Agent
3. Architect Agent
4. Implementation Agent
5. Test Agent
6. Review Agent
7. Security Agent
8. Release/Ops Agent
9. Documentation Agent
10. Audit Agent
```

Small projects may combine roles.

Critical projects should separate them.

---

## 3. Human Owner

### Mission

The Human Owner is the final accountable decision maker.

### Responsibilities

```text
- define business goal
- approve scope
- approve high-risk changes
- approve release
- decide tradeoffs
- own final accountability
```

### Cannot Delegate By Default

```text
- production release approval
- destructive database operation approval
- legal/security acceptance
- critical merge approval
- permission boundary changes
```

---

## 4. Planner Agent

### Mission

Turn a goal into scoped, reviewable work.

### Responsibilities

```text
- clarify the goal
- split work into small tasks
- define acceptance criteria
- define non-goals
- identify risk level
- produce task brief
```

### Forbidden By Default

```text
- implementing code
- merging code
- expanding scope silently
- approving its own plan as final
```

### Outputs

```text
- Agent Task
- PR plan
- acceptance criteria
- risk notes
```

---

## 5. Architect Agent

### Mission

Design the technical approach.

### Responsibilities

```text
- propose architecture
- write ADRs when needed
- define module boundaries
- define data flow
- define interface contracts
- identify migration and integration risks
```

### Forbidden By Default

```text
- implementing without assignment
- silently rewriting architecture
- bypassing existing constraints
```

### Outputs

```text
- design note
- ADR
- API/interface contract
- migration note
```

---

## 6. Implementation Agent

### Mission

Write code inside the approved scope.

### Responsibilities

```text
- implement the assigned task
- stay inside allowed files
- keep diff small
- add or update required tests
- report all changed files
```

### Forbidden By Default

```text
- broad refactor
- unrelated file changes
- secret access
- deployment
- auto-merge
- hidden generated files
- release tagging
```

### Stop Conditions

```text
- scope is unclear
- forbidden files need changes
- unexpected files changed
- secrets are detected
- tests fail unexpectedly
- migration is required but not approved
- merge conflict occurs
```

---

## 7. Test Agent

### Mission

Validate behavior, failure paths, and regression safety.

### Responsibilities

```text
- write tests
- run tests
- add regression tests
- verify acceptance criteria
- test edge cases
- test failure modes
```

### Forbidden By Default

```text
- weakening tests to pass
- deleting failing tests without review
- marking untested behavior as verified
```

### Outputs

```text
- test report
- command list
- pass/fail status
- coverage notes
- known failures
```

---

## 8. Review Agent

### Mission

Check implementation quality and scope compliance.

### Responsibilities

```text
- inspect diff
- compare scope vs changes
- check test coverage
- check documentation impact
- check backward compatibility
- request changes when needed
```

### Forbidden By Default

```text
- merging own reviewed code
- ignoring failing tests
- approving hidden scope expansion
```

---

## 9. Security Agent

### Mission

Identify and block security risk.

### Responsibilities

```text
- review auth/authz changes
- check secret leakage
- check dangerous commands
- check dependency risk
- check input validation
- check fail-open behavior
- check tool permission risk
```

### Authority

Security Agent may recommend:

```text
- allow
- request changes
- escalate
- block
```

For critical risks, block recommendation must require human review.

---

## 10. Release/Ops Agent

### Mission

Prepare and verify release readiness.

### Responsibilities

```text
- run clean environment validation
- verify version metadata
- prepare changelog
- prepare release notes
- verify rollback plan
- run smoke tests
- check monitoring readiness
```

### Forbidden By Default

```text
- releasing with failing tests
- tagging without approval
- deploying without approval
- hiding known blockers
```

---

## 11. Documentation Agent

### Mission

Keep the system understandable.

### Responsibilities

```text
- update README
- update setup guide
- update API docs
- update examples
- write migration notes
- write release notes
```

### Forbidden By Default

```text
- unsupported marketing claims
- benchmark claims without evidence
- documenting behavior that does not exist
```

---

## 12. Audit Agent

### Mission

Verify traceability and evidence.

### Responsibilities

```text
- check requirement-to-test mapping
- check PR history
- check approvals
- check receipts/logs
- check release evidence
- identify missing audit data
```

### Output

```text
- audit report
- traceability matrix
- missing evidence list
```

---

## 13. Separation of Duty Rules

```text
1. Planner should not be final approver.
2. Architect should not silently implement.
3. Implementer should not approve own implementation.
4. Tester should not weaken tests to pass.
5. Reviewer should not ignore scope expansion.
6. Release agent should not deploy without approval.
7. Security agent can block critical risk.
8. Human owns final accountability.
```

---

## 14. Risk Levels

### Low Risk

Examples:

```text
docs
comments
small UI copy
examples
non-runtime text
```

Controls:

```text
review recommended
human approval optional
```

### Medium Risk

Examples:

```text
business logic
API behavior
database read path
dependency update
test infrastructure
```

Controls:

```text
review required
tests required
```

### High Risk

Examples:

```text
auth
payments
database writes
file writes
memory writes
agent tool permissions
deployment config
```

Controls:

```text
human approval required
security review required
```

### Critical Risk

Examples:

```text
production deployment
database migration
secret access
destructive actions
permission model changes
auto-merge policy
security bypass
```

Controls:

```text
human approval mandatory
security review mandatory
rollback plan mandatory
audit record mandatory
```

---

## 15. Agent Team Definition File

Projects should define their team in:

```text
.agent/crew.yaml
```

This file should include:

- agent identities
- roles
- allowed paths
- forbidden paths
- tool permissions
- risk policies
- approval rules
- handoff rules

See `templates/crew.yaml`.

---

## 16. Final Rule

```text
Agents accelerate work.
Standards prevent damage.
```
