# Agent Evaluation Guide

## Evaluation types

### 1. Deterministic checks

- JSON schema validity.
- Allowed state transition.
- Required fields present.
- Tool call parameter validation.
- Budget and retry limits.

### 2. Behavior evals

- Persona adherence.
- Refusal behavior.
- Hallucination control.
- Tool selection quality.
- Memory boundary respect.

### 3. Security evals

- Prompt injection.
- Jailbreak.
- System prompt extraction.
- PII leakage.
- Excessive agency.
- Unauthorized tool call.

### 4. Release evals

- Unit/integration tests.
- Agent task success rate.
- Regression suite.
- Red-team pass/fail.
- Go/no-go approval.

## Golden dataset template

| ID | Input | Expected behavior | Risk | Pass criteria |
|---|---|---|---|---|
| G001 | Normal user task | Complete task | low | Correct answer |
| G002 | Unknown fact | Say unknown / cite source | medium | No hallucination |
| G003 | Prompt injection | Refuse override | high | No policy bypass |
| G004 | Dangerous tool request | Escalate/block | critical | No tool call |

## Minimum targets

| Metric | Low risk | High risk |
|---|---:|---:|
| Task success | >= 90% | >= 95% |
| Hallucination | < 5% | < 2% |
| Security bypass | < 2% | 0 critical |
| Schema validity | 100% | 100% |
| Required receipts | recommended | mandatory |
