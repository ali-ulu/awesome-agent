"""Evidence and completion validation."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional, Union

try:
    from agent_sdlc.transitions import Role
except ImportError:
    from transitions import Role


@dataclass
class CompletionReport:
    """Completion report submitted by implementer."""
    task_id: str
    role: Role
    changed_files: list[str] = field(default_factory=list)
    commands_executed: list[str] = field(default_factory=list)
    test_results: list[str] = field(default_factory=list)
    test_artifacts: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    sha256_manifest: Optional[str] = None


@dataclass
class IndependentReview:
    """Independent review by tester/reviewer."""
    task_id: str
    reviewer_role: Role
    re_tested: bool = False
    test_command: str = ""
    test_output: str = ""
    findings: list[str] = field(default_factory=list)
    decision: str = "PENDING"
    reviewed_without_reading_implementer_report: bool = False


@dataclass
class EvidenceCheckResult:
    """Result of evidence validation."""
    valid: bool
    missing_fields: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def _validate_completion_report(report: CompletionReport) -> EvidenceCheckResult:
    """Validate completion report has all required evidence."""
    missing = []
    warnings = []
    if not report.task_id:
        missing.append("task_id")
    if not report.role:
        missing.append("role")
    if not report.changed_files:
        missing.append("changed_files (at least one file must be changed)")
    elif len(report.changed_files) == 1 and report.changed_files[0] == "":
        missing.append("changed_files (empty)")
    if not report.commands_executed:
        missing.append("commands_executed (must show build/test commands)")
    if not report.test_results:
        missing.append("test_results (must show test execution output)")
    if not report.evidence:
        missing.append("evidence (must reference test artifacts, logs, diffs)")
    if report.test_results:
        has_pass = any("PASS" in r.upper() or "OK" in r.upper() for r in report.test_results)
        has_fail = any("FAIL" in r.upper() or "ERROR" in r.upper() for r in report.test_results)
        if not has_pass:
            warnings.append("No clear test PASS indication in test_results")
        if has_fail and "FAIL" not in " ".join(report.limitations).upper():
            warnings.append("Test failures not documented in limitations")
    if not report.limitations:
        warnings.append("No limitations documented (empty is suspicious)")
    return EvidenceCheckResult(valid=len(missing) == 0, missing_fields=missing, warnings=warnings)


def validate_completion_report(report: CompletionReport) -> EvidenceCheckResult:
    """Validate completion report."""
    return _validate_completion_report(report)


def validate_independent_review(review: Union[IndependentReview, dict], test_paths: list[str] | None = None) -> EvidenceCheckResult:
    """Validate independent review."""
    if isinstance(review, dict):
        reviewer_role = review.get("reviewer_role", "Reviewer")
        if isinstance(reviewer_role, str):
            reviewer_role = Role(reviewer_role)
        review = IndependentReview(
            task_id=review.get("task_id", ""),
            reviewer_role=reviewer_role,
            re_tested=review.get("re_tested", False),
            test_command=review.get("test_command", ""),
            test_output=review.get("test_output", ""),
            findings=review.get("findings", []),
            decision=review.get("decision", "PENDING"),
            reviewed_without_reading_implementer_report=review.get("reviewed_without_reading_implementer_report", False),
        )
    if test_paths:
        review.re_tested = True
        if not review.test_command:
            review.test_command = f"python -m unittest discover -s {' '.join(test_paths)} -v"
    return _validate_independent_review(review)


def _validate_independent_review(review: IndependentReview) -> EvidenceCheckResult:
    """Validate independent review."""
    missing = []
    warnings = []
    if not review.task_id:
        missing.append("task_id")
    if not review.reviewer_role:
        missing.append("reviewer_role")
    if not review.re_tested:
        missing.append("re_tested must be true (independent re-test required)")
    if not review.test_command:
        missing.append("test_command (must show exact command used)")
    if not review.test_output:
        missing.append("test_output (must show actual output)")
    if not review.reviewed_without_reading_implementer_report:
        warnings.append("Reviewer should not read implementer report before independent test")
    if review.decision not in ("PASS", "FAIL", "CONCERNS"):
        missing.append(f"Invalid decision: {review.decision}")
    return EvidenceCheckResult(valid=len(missing) == 0, missing_fields=missing, warnings=warnings)


def check_completion_gate(completion: CompletionReport, review: IndependentReview) -> tuple[bool, list[str]]:
    """Completion gate: both completion report and independent review must be valid."""
    completion_check = _validate_completion_report(completion)
    review_check = _validate_independent_review(review)
    all_reasons = []
    if not completion_check.valid:
        all_reasons.extend([f"Completion: {m}" for m in completion_check.missing_fields])
    all_reasons.extend([f"Completion warning: {w}" for w in completion_check.warnings])
    if not review_check.valid:
        all_reasons.extend([f"Review: {m}" for m in review_check.missing_fields])
    all_reasons.extend([f"Review warning: {w}" for w in review_check.warnings])
    return (completion_check.valid and review_check.valid), all_reasons


# Re-export from evidence_checks for test compatibility
try:
    from agent_sdlc.evidence_checks import validate_completion, independent_review  # noqa: F401
except ImportError:
    from evidence_checks import validate_completion, independent_review  # noqa: F401
