# AGENTS.md — Awesome Agent SDLC Dogfooding Rules

This repository dogfoods the Awesome Agent SDLC standard.

Any coding agent working in this repository must follow these rules before changing files, reporting completion, or opening a pull request.

## Mission

This repo is a vendor-neutral open standard for safe, reviewable, and auditable AI-agent software development.

Core principle:

> Done is not a statement. Done is a verifiable state.

## Required Reading

Before making changes, read the relevant standard files:

- `README.md` — project overview
- `STANDARD.md` — Agent SDLC lifecycle
- `AGENT_WORKFORCE_STANDARD.md` — agent roles and separation of duties
- `A2A_HANDOFF_PROTOCOL.md` — handoff envelope and state machine
- `JUDGE_PROTOCOL.md` — allow/deny/escalate decision layer
- `docs/TRUTH_AND_COMPLETION_GUARD.md` — evidence and completion policy
- `CONFORMANCE.md` — conformance expectations
- `SECURITY.md` — security reporting and safety expectations

## Agent Operating Rules

- Do not auto-merge.
- Do not push directly to protected branches unless explicitly instructed by the human owner.
- Do not create production, release, deployment, or destructive changes without explicit human approval.
- Do not introduce vendor lock-in or vendor-specific assumptions into core standards.
- Keep this repo vendor-neutral: examples may mention tools, but standards must remain tool-agnostic.
- Prefer small, reviewable diffs.
- Do not mix unrelated refactors with feature or documentation changes.
- Do not stage or commit runtime artifacts, caches, logs, local databases, secrets, or generated junk.

## No Skeleton Delivery

Do not present incomplete work as complete.

Unless a stub is explicitly requested, do not leave:

- `TODO`
- `FIXME`
- `XXX`
- `PLACEHOLDER`
- `pass`
- `...`
- `NotImplementedError`
- empty function bodies
- fake tests
- skipped tests without reason
- pseudo-code presented as implementation
- “left for later” implementation gaps

If a change cannot be completed, report it as `INCOMPLETE` with the exact blocker.

## Truth and Evidence Rules

No claim is trusted without evidence.

Before saying “done”, “implemented”, “fixed”, “validated”, or “tests passed”, provide evidence:

- changed files
- exact commands run
- exact test result
- relevant output or assertion
- known limitations, if any

Never claim tests passed unless they actually ran and passed.

## Required Validation Commands

For repository-level changes, run:

```bash
python scripts/validate_repo.py
python scripts/validate_handoff.py examples/a2a-handoff-example.json
python scripts/validate_completion.py examples/completion-report-example.json
python -m unittest discover -s tests
```

For documentation-only changes, at minimum run:

```bash
python scripts/validate_repo.py
```

If a command cannot be run, report the exact reason.

## Completion Report

Every agent response that claims completion must end with:

```md
# Completion Report

## Goal
<requested goal>

## Implementation Summary
<what changed>

## Files Changed
- <path>: <reason>

## Tests Run
```bash
<exact commands>
```

## Test Result
PASS / FAIL / NOT RUN

## Evidence
- <specific proof>

## Placeholder Scan
PASS / FAIL

## Remaining Work
None / <specific remaining work>

## Final Status
COMPLETE / INCOMPLETE
```

## State Machine Discipline

For protocol or example changes, preserve the task state machine unless explicitly updating the standard:

```text
DRAFT -> PROPOSED -> DESIGNED -> EXECUTED -> VERIFIED -> STAGED -> DEPLOYED
```

Invalid transitions must be denied by the JUDGE layer.

## Security Rules

- Do not expose secrets.
- Do not add real credentials to examples.
- Use fake/example tokens only.
- Treat prompt injection, excessive agency, silent memory writes, and false completion as security risks.
- Any change touching `engine/guards/`, schemas, GitHub Actions, or validation scripts requires tests.

## PR Rules

Pull requests must explain:

- purpose
- files changed
- tests run
- compatibility impact
- security impact
- whether any conformance requirement changed

## Human Escalation

Stop and ask for human review if:

- scope is unclear
- tests fail unexpectedly
- a schema-breaking change is required
- a security rule must be weakened
- a protocol transition changes
- a generated artifact or secret appears in the diff
