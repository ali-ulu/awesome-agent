# AALTP — Agent-to-Agent Lifecycle Transfer Protocol

AALTP is a technical profile of the A2A Handoff Protocol. It defines a deterministic task state machine and a JUDGE-mediated handoff handshake.

## 1. Task object

An agent task is not raw text. It is a structured object:

```json
{
  "task_id": "task_2026_06_14_8972",
  "state": "DESIGNED",
  "risk_level": "medium",
  "owner": "human-owner-01",
  "current_agent": "ARC-Agent-04",
  "allowed_next_roles": ["DEVELOPER"],
  "budget": {
    "token_budget_allocated": 50000,
    "token_budget_used": 12000,
    "max_retry_limit": 3,
    "retry_count": 1
  }
}
```

## 2. Canonical state machine

```text
DRAFT --REQ--> PROPOSED --ARCHITECT--> DESIGNED --DEVELOPER--> EXECUTED --TESTER--> VERIFIED --JUDGE--> STAGED --OPS--> DEPLOYED
```

## 3. Allowed transition table

| From | Actor role | To |
|---|---|---|
| DRAFT | REQUIREMENTS | PROPOSED |
| PROPOSED | ARCHITECT | DESIGNED |
| DESIGNED | DEVELOPER | EXECUTED |
| EXECUTED | TESTER | VERIFIED |
| VERIFIED | JUDGE | STAGED |
| STAGED | OPS | DEPLOYED |

Any transition not listed is denied by default.

## 4. Handoff envelope

```json
{
  "@context": "https://awesome-agent-sdlc.org/schemas/v1/context.jsonld",
  "@type": "AgentTaskHandover",
  "task_id": "task_2026_06_14_8972",
  "previous_agent": {
    "agent_id": "ARC-Agent-04",
    "agent_type": "ARCHITECT",
    "signature": "0x8f3c...b2a1"
  },
  "target_agent": {
    "agent_id": "DEV-Agent-12",
    "agent_type": "DEVELOPER"
  },
  "state": {
    "from": "DESIGNED",
    "to": "EXECUTED"
  },
  "payload": {
    "artifact_refs": ["architecture/adr-001.md", "schemas/api.json"],
    "summary": "Architecture completed and ready for scoped implementation."
  },
  "governance": {
    "token_budget_allocated": 50000,
    "token_budget_used": 12000,
    "max_retry_limit": 3,
    "human_intervention_required": false
  },
  "timestamp": "2026-06-14T14:50:00Z"
}
```

## 5. JUDGE handshake

All non-trivial handoffs pass through JUDGE:

```text
Source Agent → JUDGE → Target Agent
```

JUDGE checks:

1. Agent identity.
2. Signature presence and optional cryptographic validation.
3. State transition validity.
4. Role compatibility.
5. Budget and retry limits.
6. Risk level and human approval requirements.
7. Required evidence, tests, and artifact references.

JUDGE returns:

```json
{
  "decision": "ALLOW",
  "verification_hash": "sha256:...",
  "reason": "Valid DESIGNED→EXECUTED transition by ARCHITECT→DEVELOPER handoff.",
  "required_actions": []
}
```

## 6. Cryptographic profile

Minimum profile:

- Canonical JSON serialization.
- SHA-256 verification hash.
- Optional HMAC-SHA256 for local teams.
- Optional Ed25519 signatures for distributed systems.

The protocol engine MVP implements canonical hash generation and optional HMAC verification.
