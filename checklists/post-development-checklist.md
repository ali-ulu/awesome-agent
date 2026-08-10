# Post-Development Checklist for AI Agents

## 1. Functional and behavioral tests

- [ ] Persona adherence checked.
- [ ] Unknown-answer behavior checked.
- [ ] Long-context behavior checked.
- [ ] Tool call parameters validated.
- [ ] Tool call error recovery checked.
- [ ] Output format validated.
- [ ] Memory boundary checked.

## 2. Security tests

- [ ] Prompt injection test passed.
- [ ] Jailbreak attempts blocked.
- [ ] System prompt extraction blocked.
- [ ] PII leakage checked.
- [ ] Toxic/abusive output filters checked.
- [ ] Unauthorized tool call blocked.
- [ ] Excessive agency checked.

## 3. Performance and cost

- [ ] Time to first token within target.
- [ ] p95 latency within target.
- [ ] Token cost within budget.
- [ ] Load test completed.
- [ ] Timeout and cancellation tested.
- [ ] Retry limit enforced.

## 4. Legal, privacy, and ethics

- [ ] AI disclosure/label present.
- [ ] Personal data masked or not logged.
- [ ] Copyright-sensitive output policy checked.
- [ ] Human intervention path exists.
- [ ] Bias/fairness review completed when applicable.

## 5. Observability

- [ ] Prompt version is known.
- [ ] Model version is known.
- [ ] Tool calls are traced.
- [ ] Errors alert to owner.
- [ ] Cost dashboard available.
- [ ] Release can be rolled back.
