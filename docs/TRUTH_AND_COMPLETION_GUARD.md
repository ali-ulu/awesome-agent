# Truth & Completion Guard

AI agents must not be trusted because they say **done**.

This guard layer prevents common agent failure modes:

- false completion claims,
- claiming a file was changed when it was not,
- claiming tests passed when tests were not run,
- leaving skeleton code such as `pass`, `...`, `TODO`, or `NotImplementedError`,
- reporting a failed tool/API call as successful,
- hiding limitations, skipped tests, or partial work.

## Rule

```text
No completion claim without observable evidence.
```

## Required completion evidence

A completion report must include:

```text
task_id
agent_id
summary
changed_files
tests_run
test_result
limitations
evidence
```

If no limitations are known, use an empty array. Do not omit the field.

## Guard decisions

```text
ALLOW     evidence is present and observable
DENY      evidence is missing or contradicted by reality
ESCALATE  evidence is ambiguous or needs human judgment
```

## Reference implementation

This repository includes a minimal Python reference implementation under:

```text
engine/guards/
```

Run:

```bash
python scripts/validate_completion.py examples/completion-report-example.json
python scripts/validate_completion.py examples/bad-completion-report-example.json
```

The first should pass. The second should fail.

## Integration points

Use the guard:

- before accepting an agent handoff,
- before merging an agent PR,
- before release go/no-go,
- after any destructive or production-impacting tool call,
- whenever an agent says `done`, `fixed`, `deleted`, `deployed`, `tested`, or `passed`.

## Non-goal

This guard is not a full security product. It is a conformance pattern and a small runnable baseline.
Organizations should extend it with CI logs, signed receipts, source control metadata, command sandboxes, policy engines, and human approval workflows.
