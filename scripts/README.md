# Scripts — Validation Scripts

This folder contains the CLI scripts that check repository and protocol conformance.

## Scripts

| Script | Purpose |
| --- | --- |
| `validate_repo.py` | Checks that the required standard files exist in the repository |
| `validate_handoff.py` | Validates an A2A handoff JSON file's state transitions and HMAC signature |
| `validate_completion.py` | Validates a completion report's evidence chain and truth check |

## Usage

```bash
make validate                              # Run all validations
python3 validate_repo.py                   # Repository conformance
python3 validate_handoff.py ../examples/a2a-handoff-example.json
python3 validate_completion.py ../examples/completion-report-example.json
```
