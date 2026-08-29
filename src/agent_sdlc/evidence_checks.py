"""Evidence-based completion validation functions."""
from __future__ import annotations

from typing import Union

try:
    from agent_sdlc.evidence import CompletionReport, Role
except ImportError:
    from evidence import CompletionReport, Role


def validate_completion(report: Union[CompletionReport, dict]) -> dict:
    """Validate completion report - accepts CompletionReport object or dict.
    Returns dict with 'valid', 'errors', 'warnings' keys for test compatibility."""
    if isinstance(report, dict):
        role_val = report.get("role", "Implementer")
        if isinstance(role_val, str):
            role_val = Role(role_val)
        limitations = report.get("limitations", [])
        if isinstance(limitations, str):
            limitations = [limitations] if limitations else []
        report = CompletionReport(
            task_id=report.get("task_id", ""),
            role=role_val,
            changed_files=report.get("changed_files", []),
            commands_executed=report.get("commands_executed") or report.get("commands", []),
            test_results=report.get("test_results") or report.get("tests", []),
            test_artifacts=report.get("test_artifacts", []),
            limitations=limitations,
            evidence=report.get("evidence", []),
            sha256_manifest=report.get("sha256_manifest"),
        )
    return _validate(report)


def _validate(report: CompletionReport) -> dict:
    """Internal validation logic."""
    missing = []
    warnings = []
    if not report.task_id:
        warnings.append("No task_id provided")
    if not report.role:
        warnings.append("No role provided")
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
    return {"valid": len(missing) == 0, "errors": missing, "warnings": warnings}


def independent_review(test_paths: list[str] | None = None) -> dict:
    """Run independent review by executing tests.
    Returns dict with 'passed', 'failed', 'output' keys."""
    import subprocess
    import sys
    passed = 0
    failed = 0
    output = ""
    if test_paths:
        for path in test_paths:
            try:
                result = subprocess.run(
                    [sys.executable, "-m", "unittest", "discover", "-s", path, "-v"],
                    capture_output=True, text=True, timeout=60,
                )
                output += result.stdout + result.stderr
                for line in result.stdout.splitlines():
                    if line.startswith("test_") and " ... ok" in line:
                        passed += 1
                    elif line.startswith("test_") and (" ... FAIL" in line or " ... ERROR" in line):
                        failed += 1
            except Exception as e:
                output += f"Error running tests: {e}\n"
                failed += 1
    return {"passed": passed, "failed": failed, "output": output}
