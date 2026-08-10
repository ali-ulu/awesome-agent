# Standards and Framework Mapping

This repository is not a replacement for formal standards. It maps practical agentic software development controls to established references.

| Area | Practical control in this repo | Related external references |
|---|---|---|
| Software lifecycle | STANDARD.md | ISO/IEC/IEEE 12207 |
| AI governance | GOVERNANCE.md | ISO/IEC 42001, ISO/IEC 38507 |
| AI risk | SECURITY.md, risk checklists | ISO/IEC 23894, NIST AI RMF |
| LLM security | SECURITY.md, checklists/security.md | OWASP LLM Top 10, MITRE ATLAS |
| Requirements traceability | AGENT_TASK_TEMPLATE.md, receipts | ISO/IEC/IEEE 29148, IEC 62304-like traceability |
| Architecture decisions | ADR expectation | ISO/IEC/IEEE 42010 |
| DevOps | release checklist, GitHub Action | DORA, CI/CD practices |
| MLOps/LLMOps | AgentOps Master Plan | MLOps, LLMOps community practices |
| Human oversight | HITL pattern, JUDGE protocol | EU AI Act risk-based oversight |

## Minimal compliance evidence

A project using this standard should be able to show:

1. Why the agent exists.
2. What it is allowed to do.
3. Which tools it can call.
4. Which human owns approval.
5. What tests were run.
6. What risky actions were blocked.
7. What was deployed and how to roll it back.
8. What receipts prove the action history.
