# Implementation Guide

## Step 1 — Add standard files to your repository

Copy the following files:

```text
AGENT_WORKFORCE_STANDARD.md
A2A_HANDOFF_PROTOCOL.md
JUDGE_PROTOCOL.md
schemas/
templates/
checklists/
```

## Step 2 — Define your crew

Create `.agent/crew.yaml` or use `templates/crew.yaml`.

Minimum:

```yaml
project: my-project
tier: 1
agents:
  planner:
    role: PLANNER
  architect:
    role: ARCHITECT
  developer:
    role: DEVELOPER
  tester:
    role: TESTER
  reviewer:
    role: REVIEWER
  release:
    role: OPS
policies:
  auto_merge: false
  production_deploy_requires_human: true
```

## Step 3 — Force structured tasks

Use `templates/AGENT_TASK_TEMPLATE.md` for all agent assignments.

## Step 4 — Force structured handoff

Use `schemas/handoff.schema.json` and validate with:

```bash
python scripts/validate_handoff.py examples/a2a-handoff-example.json
```

## Step 5 — Gate risky actions

Use JUDGE before:

- file write outside allowed paths
- tool permission expansion
- memory write
- database migration
- deployment
- secret access
- external network action

## Step 6 — Release only with evidence

Use:

```text
checklists/agent-production-readiness.md
checklists/go-no-go-release.md
```

## Step 7 — Track receipts

For critical actions, store receipts under:

```text
.agent/receipts/YYYY-MM-DD/<receipt-id>.json
```
