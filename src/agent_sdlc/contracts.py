"""Contract loading and validation (JSON Schema)."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

try:
    import jsonschema
    from jsonschema import validate, ValidationError
    JSONSCHEMA_AVAILABLE = True
except ImportError:
    JSONSCHEMA_AVAILABLE = False
    validate = None  # type: ignore
    ValidationError = Exception  # type: ignore


class ContractError(Exception):
    """Contract validation error."""


def load_schema(schema_name: str, schemas_dir: Path | None = None) -> dict[str, Any]:
    """Load JSON schema by name from schemas directory."""
    if schemas_dir is None:
        schemas_dir = Path(__file__).parent.parent.parent / "schemas"
    
    schema_path = schemas_dir / schema_name
    if not schema_path.exists():
        raise ContractError(f"Schema not found: {schema_path}")
    
    content = schema_path.read_text(encoding="utf-8")
    return json.loads(content)


def validate_instance(instance: dict[str, Any], schema: dict[str, Any]) -> tuple[bool, list[str]]:
    """Validate instance against schema. Returns (is_valid, errors)."""
    if not JSONSCHEMA_AVAILABLE:
        return True, ["jsonschema not installed, skipping validation"]
    
    try:
        validate(instance=instance, schema=schema)
        return True, []
    except ValidationError as e:
        return False, [str(e)]
    except Exception as e:
        return False, [f"Validation error: {e}"]


def validate_file(file_path: Path, schema_name: str, schemas_dir: Path | None = None) -> tuple[bool, list[str]]:
    """Validate JSON file against named schema."""
    content = file_path.read_text(encoding="utf-8")
    instance = json.loads(content)
    schema = load_schema(schema_name, schemas_dir)
    return validate_instance(instance, schema)


def validate_all_examples(schemas_dir: Path | None = None, examples_dir: Path | None = None) -> dict[str, tuple[bool, list[str]]]:
    """Validate all examples against their schemas."""
    if schemas_dir is None:
        schemas_dir = Path(__file__).parent.parent.parent / "schemas"
    if examples_dir is None:
        examples_dir = Path(__file__).parent.parent.parent / "examples"
    
    results = {}
    
    if not examples_dir.exists():
        return {"error": (False, ["examples directory not found"])}
    
    for example_file in examples_dir.rglob("*.json"):
        # Try to find matching schema
        schema_name = example_file.stem + ".schema.json"
        schema_path = schemas_dir / schema_name
        
        if not schema_path.exists():
            # Try without .schema
            schema_name = example_file.stem + ".json"
            schema_path = schemas_dir / schema_name
        
        if schema_path.exists():
            is_valid, errors = validate_file(example_file, schema_name, schemas_dir)
            results[str(example_file.relative_to(examples_dir))] = (is_valid, errors)
        else:
            results[str(example_file.relative_to(examples_dir))] = (False, [f"No matching schema for {example_file.name}"])
    
    return results


def check_judge_decision_schema_compatibility(engine_output: dict[str, Any], schemas_dir: Path | None = None) -> tuple[bool, list[str]]:
    """Verify judge engine output matches judge-decision.schema.json."""
    schema = load_schema("judge-decision.schema.json", schemas_dir)
    return validate_instance(engine_output, schema)


# Minimal fallback validation when jsonschema not available
def basic_validate(instance: dict[str, Any], schema: dict[str, Any]) -> tuple[bool, list[str]]:
    """Basic validation without jsonschema - checks required fields only."""
    required = schema.get("required", [])
    missing = [field for field in required if field not in instance]
    if missing:
        return False, [f"Missing required fields: {missing}"]
    return True, []


def validate_with_fallback(instance: dict[str, Any], schema: dict[str, Any]) -> tuple[bool, list[str]]:
    """Use jsonschema if available, otherwise basic validation."""
    if JSONSCHEMA_AVAILABLE:
        return validate_instance(instance, schema)
    return basic_validate(instance, schema)