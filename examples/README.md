# Examples — Sample Files

This folder contains real-world usage examples for the protocols and validation scripts.

## Examples

| File | Description |
| --- | --- |
| `a2a-handoff-example.json` | A valid task handoff conforming to the A2A Handoff Protocol |
| `invalid-transition-example.json` | Example of an invalid state transition (the validation script returns an error) |
| `completion-report-example.json` | A correct completion report (conforms to the Truth & Completion Guard) |
| `bad-completion-report-example.json` | Example of a flawed completion report |
| `judge-decision-example.json` | Example JUDGE approval decision |
| `small-project-crew.yaml` | Example agent crew for a small project |
| `enterprise-agent-team.yaml` | Example agent crew at enterprise scale |

## Try It

```bash
python3 ../scripts/validate_handoff.py a2a-handoff-example.json           # valid → OK
python3 ../scripts/validate_handoff.py invalid-transition-example.json    # invalid → ERROR
python3 ../scripts/validate_completion.py completion-report-example.json  # valid → OK
```
