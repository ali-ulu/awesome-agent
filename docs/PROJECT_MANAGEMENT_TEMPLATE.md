# Agentic Software Project Management Template

## Project

- Name:
- Owner:
- Risk class: low / medium / high / critical
- Methodology: Agile / V-Model / DevOps / AgentOps hybrid
- Human approval owner:

## Goal

Write the project goal in one paragraph.

## Non-goals

- 

## Success metrics

| Metric | Target | Owner |
|---|---:|---|
| Task success rate | >= 90% | QA |
| Release rollback time | <= 15 min | Ops |
| Guardrail bypass | 0 critical | Security |
| Cost / 1K interactions | budget-bound | PM |

## Agent crew

| Role | Agent ID | Scope | Human counterpart |
|---|---|---|---|
| Planner |  | Planning only | PM |
| Architect |  | Design only | Tech Lead |
| Developer |  | Scoped code changes | Senior Dev |
| Tester |  | Tests and evals | QA Lead |
| Reviewer |  | Independent review | Tech Lead |
| Security |  | Threat/security review | Security Lead |
| Release |  | Release prep only | Release Manager |
| Audit |  | Evidence review | QA/Governance |

## Milestones

| Milestone | Exit criteria |
|---|---|
| M0 — Scope | Approved problem, non-goals, risk class |
| M1 — Design | ADR, interfaces, threat model |
| M2 — Implementation | Code + tests + scoped diff |
| M3 — Verification | Eval, security, review reports |
| M4 — Release | Go/no-go checklist + rollback |

## Evidence package

- Requirements
- ADRs
- Task handoffs
- Judge decisions
- Test reports
- Security reports
- Release notes
- Receipts

## Meeting cadence

- Daily: agent run review for blocked work.
- Weekly: risk and quality review.
- Per release: go/no-go review.
- Per incident: postmortem.
