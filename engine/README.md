# Engine — Protocol Validation Engine

This folder contains the Python engine that implements the AALTP state machine and validation layers.

## Structure

| File | Description |
| --- | --- |
| `protocol_engine.py` | AALTP task state machine, HMAC-signed handoff envelope, and transition validation engine |
| `guards/` | Validation layer modules |
| `guards/completion_gate.py` | Completion gate (prevents false completion) |
| `guards/input_sanitizer.py` | Input sanitization and injection protection |
| `guards/code_quality_guard.py` | Code quality validation gate |
| `guards/evidence_guard.py` | Evidence-backed review enforcement |
| `guards/reality_check_guard.py` | Reality check (change claims are compared against the actual filesystem) |

## Testing

```bash
make test   # runs the unit tests under tests/
```
