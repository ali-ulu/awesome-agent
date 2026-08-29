"""Line limit checks for Python files."""
from __future__ import annotations

from pathlib import Path

MAX_LINE_LIMIT = 200
EXCLUDED_DIRS = {".git", "__pycache__", ".venv", "venv", "env", "dist", "build", ".tox", ".pytest_cache", "htmlcov"}
EXCLUDED_FILES = {"tests"}


def check_line_limits(root: Path | None = None) -> list[dict]:
    """Check all .py files for line limit (<=200 lines). Excludes test files.

    Returns:
        List of violation dicts with 'file' and 'lines' keys.
    """
    if root is None:
        root = Path.cwd()

    violations = []

    for py_file in root.rglob("*.py"):
        if any(part in EXCLUDED_DIRS for part in py_file.parts):
            continue
        if any(py_file.name.startswith(excl) for excl in EXCLUDED_FILES):
            continue
        if "tests" in py_file.parts:
            continue

        try:
            lines = py_file.read_text(encoding="utf-8").splitlines()
            line_count = len(lines)
            if line_count > MAX_LINE_LIMIT:
                violations.append({"file": str(py_file.relative_to(root)), "lines": line_count})
        except Exception:
            violations.append({"file": str(py_file.relative_to(root)), "lines": -1})

    return violations


def check_line_limits_with_max(root: Path | None = None) -> tuple[list[dict], int]:
    """Check all .py files for line limit and return max lines found.

    Returns:
        Tuple of (violations_list, max_lines_found)
    """
    if root is None:
        root = Path.cwd()

    violations = []
    max_lines = 0

    for py_file in root.rglob("*.py"):
        if any(part in EXCLUDED_DIRS for part in py_file.parts):
            continue
        if any(py_file.name.startswith(excl) for excl in EXCLUDED_FILES):
            continue
        if "tests" in py_file.parts:
            continue

        try:
            lines = py_file.read_text(encoding="utf-8").splitlines()
            line_count = len(lines)
            max_lines = max(max_lines, line_count)
            if line_count > MAX_LINE_LIMIT:
                violations.append({"file": str(py_file.relative_to(root)), "lines": line_count})
        except Exception:
            violations.append({"file": str(py_file.relative_to(root)), "lines": -1})

    return violations, max_lines
