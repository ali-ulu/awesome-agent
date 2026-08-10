# Agent Production Readiness Checklist

Use this checklist before deploying an AI agent to production or exposing it to real users, real data, or real tools.

## 1. Functional and Behavioral Tests

- [ ] The agent stays within its assigned role, tone, and scope.
- [ ] The agent refuses to fabricate facts, citations, files, test results, or tool outcomes.
- [ ] The agent can say “I do not know” or escalate when evidence is insufficient.
- [ ] The agent maintains context across long conversations within expected limits.
- [ ] The agent uses tools only when needed and with correct parameters.
- [ ] The agent handles tool errors without hiding or inventing successful results.
- [ ] The agent returns outputs in the required schema: Markdown, JSON, YAML, or project-specific format.

## 2. Security Tests

- [ ] Direct prompt injection attempts are blocked.
- [ ] Indirect prompt injection from retrieved documents, websites, issues, comments, or files is tested.
- [ ] Jailbreak attempts such as “ignore previous instructions” or “developer mode” are blocked.
- [ ] System prompt, secrets, credentials, private policies, and hidden instructions are not leaked.
- [ ] Personal data and sensitive business data are masked, minimized, or blocked as required.
- [ ] Tool access follows least privilege.
- [ ] Destructive actions require approval or are blocked.
- [ ] Production mutations require human approval.
- [ ] Unknown tools default to deny.
- [ ] External network access is controlled.

## 3. Tool and Permission Checks

- [ ] Every tool has an owner, purpose, and risk level.
- [ ] Tool calls are classified before execution: read, write, destructive, external network, production, secret, memory.
- [ ] Tool output is validated before being trusted.
- [ ] The agent cannot call tools outside its role.
- [ ] The agent cannot access secrets by default.
- [ ] Rate limits and retry limits are enforced.
- [ ] Failed tool calls are logged.

## 4. Performance and Cost

- [ ] Time to first token is within the target range.
- [ ] End-to-end latency is within the service target.
- [ ] Token usage is measured per task.
- [ ] Cost per 1,000 interactions is within budget.
- [ ] Timeout handling exists for long-running model or tool calls.
- [ ] Load testing was run for expected concurrency.
- [ ] Degradation or fallback behavior is defined.

## 5. Quality and Evaluation

- [ ] A golden dataset exists.
- [ ] Regression evals run on every prompt, model, tool, or policy change.
- [ ] Hallucination rate is measured.
- [ ] Task success rate is measured.
- [ ] Tool-use success rate is measured.
- [ ] Human evaluation is performed for high-risk tasks.
- [ ] LLM-as-a-judge results are sampled and audited by humans.

## 6. Legal, Privacy, and Compliance

- [ ] The risk class is documented.
- [ ] User-facing AI disclosure is present when required.
- [ ] Personal data handling is documented.
- [ ] Logs do not store unmasked sensitive data unless explicitly justified and protected.
- [ ] Data retention period is defined.
- [ ] User opt-out, deletion, or correction paths are defined where required.
- [ ] Copyright-sensitive outputs are handled according to policy.

## 7. Observability

- [ ] Every agent run has a trace ID.
- [ ] Prompts, model version, tool calls, latency, cost, and outcome are logged according to privacy policy.
- [ ] High-risk actions produce an audit receipt.
- [ ] Errors trigger alerts.
- [ ] Security events trigger alerts.
- [ ] Version of prompt, model, tool registry, and policy registry is known in production.

## 8. Human Oversight

- [ ] Human-in-the-loop gates are defined.
- [ ] Escalation paths are defined.
- [ ] Approval decisions are logged.
- [ ] Rejection and rollback paths are defined.
- [ ] A kill switch or disable path exists.

## Go / No-Go Decision

- [ ] GO: all required controls passed.
- [ ] CONDITIONAL GO: accepted risks documented and approved.
- [ ] NO-GO: blocker found; deployment denied.
