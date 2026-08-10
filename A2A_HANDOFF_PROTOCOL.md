# A2A Handoff Protocol

Version: `v0.1-draft`

## 1. Purpose

The A2A Handoff Protocol defines how AI agents pass work to each other safely, deterministically, and auditable.

Agents must not pass unstructured free text as the only handoff artifact for serious software work.

Every handoff should be a structured envelope.

---

## 2. Core Idea

A software task should move as a stateful object, not as raw chat text.

```text
AALTP_Task
```

The task moves through a defined state machine.

---

## 3. Task State Machine

```text
[DRAFT]
   |
   | REQ / Planner Agent
   v
[PROPOSED]
   |
   | Architect Agent
   v
[DESIGNED]
   |
   | Developer Agent
   v
[EXECUTED]
   |
   | Test / Validation Agent
   v
[VERIFIED]
   |
   | JUDGE Approval
   v
[STAGED]
   |
   | Release/Ops Agent
   v
[DEPLOYED]
```

### State Definitions

| State | Meaning |
|---|---|
| `DRAFT` | Human request has entered the system. |
| `PROPOSED` | Planner converted request into scoped task. |
| `DESIGNED` | Architect attached architecture, interfaces, constraints. |
| `EXECUTED` | Developer implemented the task and produced diff/tests. |
| `VERIFIED` | Validator/Test Agent verified behavior and evidence. |
| `STAGED` | JUDGE approved the package for release staging. |
| `DEPLOYED` | Release/Ops Agent deployed or published the change. |

---

## 4. Allowed State Transitions

```text
DRAFT     → PROPOSED   by Planner/REQ Agent
PROPOSED  → DESIGNED   by Architect Agent
DESIGNED  → EXECUTED   by Implementation Agent
EXECUTED  → VERIFIED   by Test/Validation Agent
VERIFIED  → STAGED     by JUDGE Agent
STAGED    → DEPLOYED   by Release/Ops Agent
```

All other transitions must be denied unless explicitly configured.

Example:

```text
DESIGNED → DEPLOYED = DENY
DRAFT → EXECUTED = DENY
EXECUTED → DEPLOYED = DENY
```

---

## 5. Standard Handoff Envelope

A handoff envelope must include:

```json
{
  "schema_version": "0.1",
  "type": "AgentTaskHandoff",
  "task_id": "task_2026_06_15_0001",
  "from_agent": {
    "agent_id": "architect-01",
    "agent_role": "ARCHITECT"
  },
  "to_agent": {
    "agent_id": "developer-01",
    "agent_role": "IMPLEMENTATION"
  },
  "state": {
    "from": "PROPOSED",
    "to": "DESIGNED"
  },
  "payload": {
    "summary": "Architecture for user authentication module.",
    "artifact_refs": [
      "docs/adr/ADR-001-auth.md",
      "docs/api/auth.openapi.yaml"
    ]
  },
  "governance": {
    "risk_level": "medium",
    "human_approval_required": false,
    "max_retry_limit": 3,
    "token_budget_allocated": 50000
  },
  "evidence": {
    "tests_run": [],
    "changed_files": [],
    "known_issues": []
  },
  "timestamp": "2026-06-15T12:00:00Z"
}
```

---

## 6. Required Fields

| Field | Required | Purpose |
|---|---:|---|
| `schema_version` | yes | Protocol compatibility. |
| `type` | yes | Envelope type. |
| `task_id` | yes | Traceability. |
| `from_agent` | yes | Sender identity. |
| `to_agent` | yes | Target identity. |
| `state.from` | yes | Current task state. |
| `state.to` | yes | Requested target state. |
| `payload` | yes | Work artifact references. |
| `governance.risk_level` | yes | Risk policy routing. |
| `evidence` | yes | Proof and trace data. |
| `timestamp` | yes | Audit timeline. |

---

## 7. Handoff Rules

```text
1. Handoff must be structured.
2. Handoff must identify both agents.
3. Handoff must include state transition.
4. Handoff must include artifact references, not only prose.
5. Handoff must include risk level.
6. Handoff must include evidence collected so far.
7. Handoff must pass JUDGE validation for restricted transitions.
8. Failed handoff must return a reason code.
```

---

## 8. Reason Codes

Recommended denial or escalation codes:

```text
INVALID_SIGNATURE
INVALID_STATE_TRANSITION
UNAUTHORIZED_AGENT_ROLE
SCOPE_VIOLATION
MISSING_EVIDENCE
RISK_REQUIRES_HUMAN_APPROVAL
TOKEN_BUDGET_EXCEEDED
FORBIDDEN_FILE_CHANGE
SECRET_ACCESS_REQUESTED
TEST_FAILURE
UNKNOWN_TOOL
POLICY_VIOLATION
```

---

## 9. Handoff Outcomes

The receiving gateway or JUDGE layer must return one of:

```text
ALLOW
DENY
ESCALATE
REQUEST_CHANGES
ROLLBACK
```

---

## 10. Idempotency

Every handoff should include an idempotency key.

This prevents duplicated tool calls, repeated deployments, or duplicate memory writes.

Recommended field:

```json
{
  "idempotency_key": "task_2026_06_15_0001:PROPOSED:DESIGNED:v1"
}
```

---

## 11. Cryptographic Integrity

For higher assurance environments, every handoff should be canonicalized and signed.

Recommended fields:

```json
{
  "signature": {
    "algorithm": "ed25519",
    "signed_by": "architect-01",
    "signature_value": "base64..."
  },
  "content_hash": "sha256..."
}
```

This is optional for small projects and recommended for serious or regulated workflows.

---

## 12. Minimal Implementation

A minimal MVP can implement:

```text
- JSON handoff envelope
- allowed transition table
- role authorization
- risk-level rule check
- verification hash
- audit log append
```
