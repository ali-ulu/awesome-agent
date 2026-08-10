# Agent Risk Register

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---:|---:|---|---|
| R1 | Prompt injection / jailbreak | High | High | Input isolation, guardrails, red-team evals | Security |
| R2 | Sensitive data leakage | Medium | Critical | DLP, PII masking, output filtering | Security/DPO |
| R3 | Excessive agency | Medium | High | Tool permissions, JUDGE, HITL | AI Lead |
| R4 | Hallucination | High | High | RAG, citations, evals, refusal policy | QA |
| R5 | Silent memory write | Medium | High | Memory admission gate | Architect |
| R6 | Auto-merge by agent | Medium | Critical | Branch protection, human approval | Release Manager |
| R7 | Unbounded shell/tool access | Medium | Critical | Sandbox, allowlist, deny unknown tools | Security |
| R8 | Token/cost explosion | Medium | Medium | Budget limits, retry limits, cost dashboard | PM/Ops |
| R9 | Supply-chain risk | Medium | High | SBOM, dependency scans, model/provider review | Security |
| R10 | Drift / degraded behavior | Medium | Medium | Monitoring, re-evaluation, rollback | Ops |
