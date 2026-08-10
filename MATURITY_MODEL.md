# Agent SDLC Maturity Model

Version: `v0.1-draft`

## Level 0 — Prompt Chaos

```text
Agents are used informally.
No scope.
No permissions.
No tests.
No review.
No audit.
```

Risk: very high.

Example:

```text
"Fix the whole project" given to an agent with full repository and shell access.
```

---

## Level 1 — Assisted Development

```text
Agents suggest code or plans.
Humans manually apply and review.
No standardized handoff.
```

Minimum controls:

```text
human review
manual testing
no production access
```

---

## Level 2 — Reviewed Agent

```text
Agents create branches or PRs.
Tests and human review are required.
```

Minimum controls:

```text
PR template
test result
human approval
changed file list
```

---

## Level 3 — Gated Agent

```text
Tool calls, file writes, shell commands, and memory writes pass through policy gates.
```

Minimum controls:

```text
action classification
allowed tools
forbidden tools
approval rules
risk levels
```

---

## Level 4 — Auditable Agent

```text
Serious agent actions produce receipts and audit trails.
```

Minimum controls:

```text
action receipt
test receipt
approval record
diff record
rollback path
```

---

## Level 5 — Governed Agent Runtime

```text
Agent identity, role separation, approval queue, memory admission, policy engine, monitoring, and audit all work together.
```

Minimum controls:

```text
agent identity
scoped role
A2A handoff protocol
JUDGE verification
policy engine
observability
incident response
```

---

## Recommended Target

Most teams should aim for:

```text
Level 3 for internal tools.
Level 4 for production software.
Level 5 for high-risk or regulated systems.
```
