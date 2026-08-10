# Pattern: Trust Receipt

## Problem

When an agent breaks something, teams need to know what happened.

## Solution

Every serious agent action should produce a receipt.

## Receipt Fields

```text
receipt_id
agent_id
task_id
action
input_hash
output_hash
files_changed
tools_used
tests_run
approval_status
risk_level
timestamp
rollback_path
```
