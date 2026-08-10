# Codex Instructions for Awesome Agent SDLC

## Primary Directive

**Always read and follow `AGENTS.md` as the canonical repository instruction file.**

This file provides GitHub Copilot/Codex-specific guidance for working with this repository.

## Repository Overview

This repository implements the **Awesome Agent SDLC** - a comprehensive standard for AI agent development, handoff protocols, workforce management, and quality assurance.

## Core Principles

1. **Standards-First**: All code must comply with Agent SDLC standards
2. **Complete Implementations**: Never generate skeleton code or stubs
3. **Test-Driven**: Always include tests with new code
4. **Vendor-Neutral**: Keep implementations platform-agnostic
5. **Validated**: Run validation before considering work complete

## Code Generation Guidelines

### When Generating Python Code

```python
# ✅ DO: Complete, validated implementations
def validate_handoff(handoff: dict) -> ValidationResult:
    """Validate A2A handoff against schema."""
    schema = load_schema('handoff.schema.json')
    validator = jsonschema.Draft7Validator(schema)
    errors = list(validator.iter_errors(handoff))
    return ValidationResult(
        valid=len(errors) == 0,
        errors=[str(e) for e in errors]
    )

# ❌ DON'T: Skeleton code or stubs
def validate_handoff(handoff: dict):
    # TODO: implement validation
    pass
```

### When Generating Documentation

```markdown
<!-- ✅ DO: Complete with examples -->
## Usage

```bash
python scripts/validate_repo.py --level 3
```

<!-- ❌ DON'T: Placeholder text -->
## Usage

Add usage instructions here.
```

## Required Validation Workflow

### Before Marking Task Complete

```bash
# 1. Repository validation
python scripts/validate_repo.py

# 2. Handoff validation (if applicable)
python scripts/validate_handoff.py examples/a2a-handoff-example.json

# 3. Completion report validation (if applicable)
python scripts/validate_completion.py examples/completion-report-example.json

# 4. Unit tests
python -m unittest discover -s tests -v
```

### Expected Output

All validations should show:
```
✓ Repository contract validation passed
✓ Handoff validation: ALLOW
✓ Completion validation: ALLOW
✓ Ran X tests in 0.XXXs - OK
```

## File Structure Awareness

```
/workspace
├── AGENTS.md                    # ← PRIMARY INSTRUCTIONS
├── STANDARD.md                  # Core standard
├── AGENT_WORKFORCE_STANDARD.md  # Workforce spec
├── A2A_HANDOFF_PROTOCOL.md      # Handoff protocol
├── JUDGE_PROTOCOL.md           # QA protocol
├── MATURITY_MODEL.md           # Maturity levels
├── CONFORMANCE.md              # Certification guide
├── README.md                   # Project overview
├── .claude/CLAUDE_CODE.md      # Claude-specific guide
├── .codex/CODEX.md             # Codex-specific guide (this file)
├── scripts/
│   ├── validate_repo.py        # Repo validation
│   ├── validate_handoff.py     # Handoff validation
│   └── validate_completion.py  # Completion validation
├── tests/                      # Unit tests
├── examples/                   # JSON examples
├── schemas/                    # JSON Schemas
├── engine/                     # Protocol engine
├── patterns/                   # Design patterns
├── anti-patterns/              # What to avoid
└── checklists/                 # Validation checklists
```

## Common Patterns

### Pattern 1: Adding a New Schema

```python
# 1. Create schema file: schemas/new-feature.schema.json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "new-feature.schema.json",
  "type": "object",
  "properties": {
    "name": {"type": "string"},
    "version": {"type": "string"}
  },
  "required": ["name", "version"]
}

# 2. Add validation script: scripts/validate_new_feature.py
import json
import jsonschema

def validate(data):
    schema = load_schema('new-feature.schema.json')
    jsonschema.validate(data, schema)

# 3. Add example: examples/new-feature-example.json
{
  "name": "example",
  "version": "1.0"
}

# 4. Test validation
python scripts/validate_new_feature.py examples/new-feature-example.json
```

### Pattern 2: Extending a Protocol

```python
# 1. Update protocol markdown with version bump
# A2A_HANDOFF_PROTOCOL.md: v1.0 → v1.1

# 2. Update schema if needed
# schemas/handoff.schema.json

# 3. Add migration guide
# docs/migrations/v1.0-to-v1.1.md

# 4. Update examples
# examples/a2a-handoff-example.json

# 5. Run all validations
make validate
```

### Pattern 3: Implementing a Guard

```python
# engine/guards/new_guard.py
from typing import Any, Dict
from .base import Guard, GuardResult

class NewGuard(Guard):
    """Description of what this guard checks."""
    
    def evaluate(self, context: Dict[str, Any]) -> GuardResult:
        # Implementation
        if not self._check_condition(context):
            return GuardResult(
                allowed=False,
                reason="Specific reason why not allowed"
            )
        return GuardResult(allowed=True)
    
    def _check_condition(self, context: Dict[str, Any]) -> bool:
        # Actual check logic
        return True

# Add to engine/guards/__init__.py
from .new_guard import NewGuard

__all__ = ['NewGuard', ...]
```

## Anti-Patterns to Avoid

### ❌ Don't Generate:

```python
# Skeleton code
def process_handoff(data):
    pass

# Incomplete implementations
class Agent:
    # TODO: implement this
    ...

# Missing error handling
def risky_operation():
    result = do_something()  # No try/except
    return result

# Hardcoded values
API_KEY = "sk-123456"  # Security risk!

# No tests
# [No test file created]
```

### ✅ Do Generate:

```python
# Complete implementation
def process_handoff(data: dict) -> ProcessingResult:
    """Process handoff with full validation."""
    try:
        validated = validate_schema(data)
        result = execute_handoff(validated)
        return ProcessingResult(success=True, data=result)
    except ValidationError as e:
        return ProcessingResult(success=False, error=str(e))

# With tests
# tests/test_process_handoff.py
def test_process_handoff_valid():
    data = load_example('valid-handoff.json')
    result = process_handoff(data)
    assert result.success is True

def test_process_handoff_invalid():
    data = {'invalid': 'data'}
    result = process_handoff(data)
    assert result.success is False
```

## Testing Requirements

### Unit Test Template

```python
import unittest
from module import function

class TestFunction(unittest.TestCase):
    
    def test_happy_path(self):
        """Test normal operation."""
        result = function(valid_input)
        self.assertIsNotNone(result)
    
    def test_edge_case_empty(self):
        """Test with empty input."""
        result = function({})
        self.assertEqual(result, expected_empty)
    
    def test_error_handling(self):
        """Test error cases."""
        with self.assertRaises(ExpectedError):
            function(invalid_input)

if __name__ == '__main__':
    unittest.main()
```

### Running Tests

```bash
# All tests
python -m unittest discover -s tests

# Specific test file
python -m unittest tests.test_module

# Specific test case
python -m unittest tests.test_module.TestClass.test_method

# With verbosity
python -m unittest discover -s tests -v

# With coverage
coverage run -m unittest discover -s tests
coverage report
```

## Completion Checklist

Before marking any task as complete:

- [ ] Code is fully implemented (no stubs)
- [ ] Tests are written and passing
- [ ] Documentation is updated
- [ ] Validation scripts pass
- [ ] Examples are added/updated
- [ ] CHANGELOG.md is updated (if applicable)
- [ ] Version numbers are bumped (if breaking change)

## Quick Reference Commands

```bash
# Validate everything
make validate

# Run tests
make test

# Validate specific level
python scripts/validate_repo.py --level 3

# Check handoff examples
python scripts/validate_handoff.py examples/*.json

# Check completion reports
python scripts/validate_completion.py examples/*.json

# View validation help
python scripts/validate_repo.py --help
```

## Integration with GitHub Copilot

### Inline Comments for Better Suggestions

```python
# Validate handoff against A2A schema
# Use jsonschema.Draft7Validator
# Return ValidationResult with errors list
def validate_handoff(handoff: dict) -> ValidationResult:
    # Copilot will suggest complete implementation
```

### Context Files

Reference relevant files in comments:
```python
# See: AGENTS.md section "Validation Requirements"
# See: schemas/handoff.schema.json
# See: tests/test_validation.py for examples
```

## Troubleshooting

### Validation Fails

```bash
# Get detailed error output
python scripts/validate_repo.py --verbose

# Check specific file
python -m json.tool examples/your-file.json > /dev/null

# Validate schema syntax
python -c "import jsonschema; jsonschema.Draft7Validator.load_schema('schema.json')"
```

### Tests Fail

```bash
# Run with traceback
python -m unittest discover -s tests -v --tb

# Run single test
python -m unittest tests.test_file.TestClass.test_method
```

## Resources

- **Primary Guide**: `AGENTS.md`
- **Core Standard**: `STANDARD.md`
- **Examples**: `examples/` directory
- **Patterns**: `patterns/` directory
- **Anti-Patterns**: `anti-patterns/` directory
- **Checklists**: `checklists/` directory
- **Schemas**: `schemas/` directory

---

**Remember**: Quality over speed. Every line of code should be production-ready, tested, and validated.
