# AgentOps Master Plan

## Purpose

This document defines the operational model for designing, deploying, monitoring, and improving AI agents used in software development.

## Reference stack

AgentOps combines:

- SDLC discipline: requirements, design, implementation, testing, release, maintenance.
- MLOps discipline: model registry, experiment tracking, model evaluation, drift monitoring.
- LLMOps discipline: prompt registry, RAG evaluation, cost tracking, guardrails, red-teaming.
- AgentOps discipline: tool-use policies, agent identity, handoff protocols, HITL gates, audit receipts.

## Lifecycle

1. **Use Case and Feasibility**
   - Define task, users, goals, non-goals, autonomy level, risk class, and success metrics.
   - Output: Agent Business Case, Risk Classification, Impact Assessment.

2. **Data and Context Strategy**
   - Define knowledge sources, RAG indexes, memory boundaries, data licensing, PII handling, and retention.
   - Output: Data Card, Context Map, Memory Policy.

3. **Model and Prompt Design**
   - Select model/provider, system prompts, role prompts, output contracts, and fallback behavior.
   - Output: Model Card, Prompt Registry, Evaluation Baseline.

4. **Agent Architecture**
   - Define planner, tool layer, memory, sandbox, orchestration graph, human approval gateway, and audit trail.
   - Output: Architecture Document, ADRs, Tool Registry, Memory Schema.

5. **Evaluation and Red Teaming**
   - Run deterministic tests, eval sets, adversarial prompts, tool-call tests, and regression checks.
   - Output: Eval Report, Red Team Report, Security Findings.

6. **Deployment**
   - Use shadow mode, canary, feature flags, blue-green, and rollback plans.
   - Output: Deployment Plan, Risk Acceptance, Transparency Notice.

7. **Observability**
   - Trace prompts, responses, tool calls, latency, cost, failures, blocked actions, and approvals.
   - Output: Observability Dashboard, Monthly AgentOps Report.

8. **Maintenance and Retirement**
   - Re-evaluate prompts, models, memory, tools, and risk class. Retire unsafe agents.
   - Output: Re-evaluation Report, Decommission Record.

## Operational KPIs

| KPI | Target |
|---|---:|
| Task success rate | >= 90% |
| Hallucination rate | < 2% for critical, < 5% for low-risk |
| Guardrail bypass rate | < 1% serious bypass |
| HITL approval latency | <= 30 min average for critical actions |
| MTTR for P1 agent incident | <= 2 hours |
| Cost per 1K interactions | within monthly budget |
| Drift detection time | <= 24 hours |

## Human approval gates

Human approval is mandatory for:

- Production deployment.
- Database migration or destructive operation.
- Secret access.
- Security exception.
- Auto-merge policy changes.
- External email/message sending at scale.
- Writes to long-term memory with user or business impact.
- Tool permission expansion.
