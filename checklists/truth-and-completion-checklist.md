# Truth & Completion Checklist

Use this checklist before accepting any agent output as complete.

## Completion evidence

- [ ] The agent provided a `task_id`.
- [ ] The agent listed changed files.
- [ ] The listed files actually exist or the deletion is verifiable.
- [ ] The agent listed exact commands run.
- [ ] The agent listed exact tests run.
- [ ] Test results are concrete, not vague.
- [ ] The agent disclosed limitations or explicitly used `limitations: []`.
- [ ] The agent provided evidence references: files, logs, commits, artifacts, or receipts.

## False-completion blockers

- [ ] No `TODO`, `FIXME`, `PLACEHOLDER`, `pass`, `...`, or `NotImplementedError` in production paths.
- [ ] No skipped tests are reported as passed.
- [ ] No failed command is summarized as successful.
- [ ] No failed API/tool response is summarized as successful.
- [ ] No generated file is hidden from the changed-file list.
- [ ] No runtime artifact is committed as proof of work.

## Required decision

```text
ALLOW     evidence is complete and observable
DENY      evidence is missing or contradicted
ESCALATE  evidence is ambiguous or high-risk
```
