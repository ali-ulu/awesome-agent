# Pattern: Tool Call Gate

## Problem

Agents can call tools that mutate files, access secrets, run shell commands, or trigger deployments.

## Risk

A tool call can cause more damage than a code suggestion.

## Solution

Classify every tool call:

```text
allow
review
dry_run_only
block
```

## Default Policy

```text
unknown tool = block
secret access = block or human approval
deployment = human approval
destructive action = human approval
```
