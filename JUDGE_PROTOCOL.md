# JUDGE Protocol

Version: `v0.1-draft`

## 1. Purpose

The JUDGE Protocol defines a verification middleware for AI-agent software workflows.

An agent should not directly hand high-risk work to another agent or release path.

The handoff should pass through a verification layer.

```text
Source Agent → JUDGE → Target Agent
```

---

## 2. Mission

The JUDGE layer verifies:

```text
- identity
- state transition
- role authorization
- scope
- risk level
- evidence
- budget
- approval requirement
- audit integrity
```

Then it returns:

```text
ALLOW
DENY
ESCALATE
REQUEST_CHANGES
ROLLBACK
```

---

## 3. Non-Goals

The JUDGE layer is not:

```text
- a general-purpose LLM judge
- a replacement for human approval
- a guarantee that code is correct
- a license to auto-merge
- a replacement for tests
```

It is a deterministic policy and evidence gate.

---

## 4. Verification Pipeline

```text
1. Parse handoff envelope
2. Validate schema
3. Verify identity
4. Verify signature/hash when present
5. Check state transition
6. Check role authorization
7. Check scope constraints
8. Check required evidence
9. Check risk policy
10. Check budget/retry limits
11. Decide
12. Emit verification receipt
13. Append audit log
```

---

## 5. Decision Model

### ALLOW

Returned when:

```text
- schema is valid
- sender role is allowed
- target role is allowed
- state transition is valid
- evidence is sufficient
- risk policy is satisfied
- no forbidden action is requested
```

### DENY

Returned when:

```text
- transition is invalid
- role is unauthorized
- forbidden files changed
- secret access requested without approval
- evidence is missing
- tests failed
- policy violation is detected
```

### ESCALATE

Returned when:

```text
- risk level requires human approval
- conflict cannot be resolved deterministically
- security exception is requested
- production mutation is requested
- approval policy is unclear
```

### REQUEST_CHANGES

Returned when:

```text
- implementation is incomplete
- tests are insufficient
- documentation is missing
- evidence is incomplete but recoverable
```

### ROLLBACK

Returned when:

```text
- dangerous state detected
- unauthorized mutation occurred
- release gate failed after staging
- security incident triggered
```

---

## 6. State Transition Policy

Default allowed transitions:

```json
{
  "DRAFT": ["PROPOSED"],
  "PROPOSED": ["DESIGNED"],
  "DESIGNED": ["EXECUTED"],
  "EXECUTED": ["VERIFIED"],
  "VERIFIED": ["STAGED"],
  "STAGED": ["DEPLOYED"],
  "DEPLOYED": []
}
```

Default denied examples:

```text
DRAFT → EXECUTED
PROPOSED → DEPLOYED
DESIGNED → STAGED
EXECUTED → DEPLOYED
```

---

## 7. Role Authorization Policy

Default role-to-transition mapping:

```json
{
  "PLANNER": ["DRAFT->PROPOSED"],
  "ARCHITECT": ["PROPOSED->DESIGNED"],
  "IMPLEMENTATION": ["DESIGNED->EXECUTED"],
  "TEST": ["EXECUTED->VERIFIED"],
  "JUDGE": ["VERIFIED->STAGED"],
  "RELEASE": ["STAGED->DEPLOYED"]
}
```

---

## 8. Risk Policy

```text
LOW       → automated check may allow
MEDIUM    → review required
HIGH      → human approval + security review required
CRITICAL  → human approval + security review + rollback plan + audit receipt required
```

---

## 9. Required Evidence by State

### PROPOSED

```text
- task summary
- acceptance criteria
- scope
- non-goals
- risk level
```

### DESIGNED

```text
- design note
- affected modules
- interface contract when needed
- security considerations
```

### EXECUTED

```text
- changed files
- implementation summary
- tests added/updated
- commands run
```

### VERIFIED

```text
- test results
- acceptance criteria verification
- regression notes
- known failures
```

### STAGED

```text
- release checklist
- rollback plan
- clean environment validation
- approval record when required
```

### DEPLOYED

```text
- deployment record
- version/tag
- monitoring confirmation
- incident watch window
```

---

## 10. Verification Hash

For every ALLOW or ESCALATE decision, JUDGE should emit a verification hash.

Recommended fields included in hash:

```text
schema_version
task_id
from_agent.agent_id
to_agent.agent_id
state.from
state.to
payload hash
risk level
decision
timestamp
```

Example:

```json
{
  "verification_hash": "sha256:..."
}
```

---

## 11. JUDGE Decision Object

```json
{
  "schema_version": "0.1",
  "type": "JudgeDecision",
  "task_id": "task_2026_06_15_0001",
  "decision": "ALLOW",
  "reason_codes": [],
  "from_state": "DESIGNED",
  "to_state": "EXECUTED",
  "verified_by": "judge-01",
  "verification_hash": "sha256:...",
  "requires_human_approval": false,
  "audit": {
    "receipt_id": "receipt_2026_06_15_0001",
    "timestamp": "2026-06-15T12:00:00Z"
  }
}
```

---

## 12. Human Approval Boundary

JUDGE must not bypass human approval for:

```text
- production deployment
- database migration
- destructive operation
- secret access
- permission model changes
- security exceptions
- legal/compliance acceptance
- high-risk autonomous actions
```

---

## 13. Fail-Closed Rule

If JUDGE cannot classify an action, transition, tool, or risk level:

```text
DENY or ESCALATE.
Never silently allow.
```

---

## 14. Minimal MVP Engine

A minimal protocol engine should implement:

```text
- load transition policy
- load role policy
- validate handoff schema
- compute content hash
- evaluate risk policy
- produce judge decision
- append audit log
```
