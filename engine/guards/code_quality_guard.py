"""Detect placeholder, skeleton, and incomplete generated code.

The goal is not to replace linters or static analysis. The goal is to catch a
common agent failure mode: claiming completion while leaving TODOs, pass bodies,
ellipses, placeholder returns, or NotImplementedError in production paths.
"""
from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from typing import Iterable


@dataclass
class GuardResult:
    valid: bool
    reason: str
    details: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"valid": self.valid, "reason": self.reason, "details": self.details}


class CodeQualityGuard:
    """Hard guard against skeleton code and obvious incomplete work."""

    FORBIDDEN_MARKERS = (
        "TODO",
        "FIXME",
        "XXX",
        "PLACEHOLDER",
        "STUB",
        "NOT IMPLEMENTED",
        "TO BE IMPLEMENTED",
    )

    PLACEHOLDER_STRING_PATTERNS = (
        re.compile(r"\bplaceholder\b", re.IGNORECASE),
        re.compile(r"\bcoming soon\b", re.IGNORECASE),
        re.compile(r"\bnot implemented\b", re.IGNORECASE),
        re.compile(r"\bmock(ed)?\s+response\b", re.IGNORECASE),
    )

    def __init__(self, allow_test_placeholders: bool = False):
        self.allow_test_placeholders = allow_test_placeholders

    def validate_python(self, code: str, *, path: str = "<generated>") -> GuardResult:
        issues: list[str] = []
        upper = code.upper()
        for marker in self.FORBIDDEN_MARKERS:
            if marker in upper:
                issues.append(f"forbidden marker found: {marker}")

        for pattern in self.PLACEHOLDER_STRING_PATTERNS:
            if pattern.search(code):
                issues.append(f"placeholder text found: {pattern.pattern}")

        try:
            tree = ast.parse(code)
        except SyntaxError as exc:
            return GuardResult(False, "python syntax validation failed", [f"{path}:{exc.lineno}: {exc.msg}"])

        for node in ast.walk(tree):
            if isinstance(node, ast.Pass):
                issues.append("AST contains pass statement")
            if isinstance(node, ast.Constant) and node.value is ...:
                issues.append("AST contains ellipsis placeholder")
            if isinstance(node, ast.Raise) and isinstance(node.exc, ast.Call):
                if getattr(node.exc.func, "id", "") == "NotImplementedError":
                    issues.append("AST raises NotImplementedError")
            if isinstance(node, ast.Raise) and getattr(node.exc, "id", "") == "NotImplementedError":
                issues.append("AST raises NotImplementedError")

        if issues:
            return GuardResult(False, "skeleton or incomplete code detected", sorted(set(issues)))
        return GuardResult(True, "code contains no obvious skeleton markers", [])

    def validate_text_files(self, files: dict[str, str], *, ignore_paths: Iterable[str] = ()) -> GuardResult:
        ignored = tuple(ignore_paths)
        issues: list[str] = []
        for path, content in files.items():
            if ignored and any(path.startswith(prefix) for prefix in ignored):
                continue
            upper = content.upper()
            for marker in self.FORBIDDEN_MARKERS:
                if marker in upper:
                    issues.append(f"{path}: forbidden marker found: {marker}")
        if issues:
            return GuardResult(False, "incomplete markers detected in changed files", issues)
        return GuardResult(True, "no incomplete markers detected in changed files", [])
