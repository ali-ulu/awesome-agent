# AGENTS.md — Agent SDLC Project Instructions

This project follows the Awesome Agent SDLC standard.

## Project Overview

- Project name: `{{PROJECT_NAME}}`
- Project type: `{{PROJECT_TYPE}}`
- Risk level: `{{LOW|MEDIUM|HIGH|CRITICAL}}`
- Primary language/runtime: `{{LANGUAGE_RUNTIME}}`

## Core Rules

- No agent action without scope.
- No tool call without classification.
- No file write without a reviewable diff.
- No production mutation without human approval.
- No auto-merge by default.
- No claim trusted without evidence.
- Done is not a statement; done is a verifiable state.

## Setup Commands

```bash
{{INSTALL_COMMAND}}
```

## Test Commands

Run the most relevant tests before reporting completion.

```bash
{{TEST_COMMAND}}
```

For full validation:

```bash
{{FULL_VALIDATION_COMMAND}}
```

## No Skeleton Delivery

Do not report incomplete code as complete.

Forbidden unless explicitly requested:

- TODO
- FIXME
- XXX
- PLACEHOLDER
- pass
- ...
- NotImplementedError
- empty function bodies
- fake tests
- skipped tests without reason
- pseudo-code presented as implementation

## Truth and Evidence

When claiming completion, provide:

- files changed
- commands run
- exact test results
- evidence of behavior
- known limitations

Never claim tests passed unless they actually ran and passed.

## Completion Report

End completed work with:

```md
# Completion Report

## Goal
{{GOAL}}

## Implementation Summary
{{SUMMARY}}

## Files Changed
- {{FILE}}: {{REASON}}

## Tests Run
```bash
{{COMMANDS}}
```

## Test Result
PASS / FAIL / NOT RUN

## Evidence
- {{EVIDENCE}}

## Placeholder Scan
PASS / FAIL

## Remaining Work
None / {{REMAINING_WORK}}

## Final Status
COMPLETE / INCOMPLETE
```

## Human Approval Required

Human approval is required for:

- production deployment
- database migration
- secret access
- destructive operation
- permission model changes
- security exceptions
- auto-merge policy changes

## Stop Conditions

Stop and report if:

- scope is unclear
- tests fail unexpectedly
- forbidden files must be touched
- secrets are needed
- a destructive action is requested
- completion cannot be proven
