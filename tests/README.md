# Tests — Unit Tests

This folder contains the unit tests for the protocol engine.

## Tests

| File | Coverage |
| --- | --- |
| `test_protocol_engine.py` | AALTP state machine, handoff envelope, HMAC signature, and JUDGE transition validation |
| `test_truth_and_completion_guards.py` | Truth & Completion Guard layers (reality check, evidence enforcement) |

## Running

```bash
make test                    # All tests
python3 -m unittest discover -s tests   # Alternative
```
