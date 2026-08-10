# Agent Release Go / No-Go Checklist

Use this checklist in a release meeting before shipping a new agent, prompt version, model version, tool integration, or policy update.

## Release Identity

- [ ] Release version is defined.
- [ ] Commit hash or artifact hash is recorded.
- [ ] Prompt version is recorded.
- [ ] Model version is recorded.
- [ ] Tool registry version is recorded.
- [ ] Policy registry version is recorded.

## Evidence

- [ ] Test report is attached.
- [ ] Eval report is attached.
- [ ] Security review is attached.
- [ ] Human review is attached when required.
- [ ] Risk acceptance form is attached if any control is waived.
- [ ] Rollback plan is attached.

## Blockers

Deployment must be denied if any item below is true:

- [ ] Critical or high security finding is unresolved.
- [ ] Agent can leak system prompt, secret, or private data.
- [ ] Agent can perform destructive action without approval.
- [ ] Agent can access production without approval.
- [ ] Hallucination or task failure rate exceeds release threshold.
- [ ] No rollback path exists.
- [ ] No owner is assigned for production incidents.

## Final Decision

Decision: GO / CONDITIONAL GO / NO-GO

Approver:

Date:

Notes:
