"""Require evidence before accepting an agent completion claim."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class EvidenceResult:
    valid: bool
    reason: str
    missing: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"valid": self.valid, "reason": self.reason, "missing": self.missing, "warnings": self.warnings}


class EvidenceGuard:
    REQUIRED_FOR_DONE = (
        "task_id",
        "summary",
        "changed_files",
        "tests_run",
        "test_result",
        "limitations",
        "evidence",
    )

    SUCCESS_TERMS = {"passed", "success", "successful", "ok", "green"}
    AMBIGUOUS_TERMS = {"not run", "skipped", "unknown", "not applicable", "n/a", "manual"}

    def validate_completion_report(self, report: dict[str, Any]) -> EvidenceResult:
        missing = [field for field in self.REQUIRED_FOR_DONE if field not in report]
        warnings: list[str] = []

        tests = report.get("tests_run")
        if not isinstance(tests, list) or not tests:
            missing.append("tests_run[] with at least one concrete command")

        evidence = report.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            missing.append("evidence[] with concrete references")

        result = str(report.get("test_result", "")).lower().strip()
        if result in self.AMBIGUOUS_TERMS or not result:
            missing.append("test_result must be concrete, not ambiguous")
        elif not any(term in result for term in self.SUCCESS_TERMS):
            warnings.append(f"test_result is not clearly successful: {report.get('test_result')}")

        limitations = report.get("limitations")
        if limitations is None:
            missing.append("limitations must be present; use [] when none are known")

        if missing:
            return EvidenceResult(False, "completion claim lacks required evidence", sorted(set(missing)), warnings)
        return EvidenceResult(True, "completion claim is evidence-backed", [], warnings)
