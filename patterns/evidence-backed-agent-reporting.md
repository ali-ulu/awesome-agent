# Pattern: Evidence-Backed Agent Reporting

## Problem

Agents can produce convincing status updates without actually completing the work.

Examples:

```text
"Tests passed" when no tests were run.
"File deleted" when the file still exists.
"Implemented" while leaving TODO/pass placeholders.
```

## Solution

Every agent completion report must be backed by observable evidence:

- changed files,
- command output,
- test commands,
- exit codes,
- receipts,
- commit hashes,
- artifact references,
- known limitations.

## Rule

```text
Claims are not evidence. Evidence must be separately verifiable.
```

## Minimal report

```json
{
  "task_id": "task_001",
  "agent_id": "developer-01",
  "summary": "Implemented scoped change.",
  "changed_files": ["src/example.py"],
  "tests_run": ["python -m unittest discover -s tests"],
  "test_result": "passed",
  "limitations": [],
  "evidence": [
    {"type": "file", "value": "src/example.py"},
    {"type": "command", "value": "python -m unittest discover -s tests"}
  ]
}
```

## Result

The reviewer, JUDGE layer, or CI can independently verify the report before accepting the work.
