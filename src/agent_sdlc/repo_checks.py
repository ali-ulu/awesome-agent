"""Repository health checks: hygiene, version sync, line limits."""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

try:
    from agent_sdlc.line_checks import (  # noqa: F401
        check_line_limits, check_line_limits_with_max,
        MAX_LINE_LIMIT, EXCLUDED_DIRS, EXCLUDED_FILES,
    )
except ImportError:
    from line_checks import (  # noqa: F401
        check_line_limits, check_line_limits_with_max,
        MAX_LINE_LIMIT, EXCLUDED_DIRS, EXCLUDED_FILES,
    )

FORBIDDEN_PATTERNS = [
    r"\.pyc$", r"__pycache__/", r"memory\.db", r"\.env$", r"\.env\.",
]
FORBIDDEN_REGEX = [re.compile(p) for p in FORBIDDEN_PATTERNS]
FORBIDDEN_DIRS = ["__pycache__"]
HYGIENE_EXCLUDE = {".git", "__pycache__", ".venv", "venv", "env", "dist", "build", ".tox", ".pytest_cache", "htmlcov"}


def check_version_sync(root: Path | None = None) -> list[str]:
    """Verify VERSION == pyproject.toml version == README.md version."""
    if root is None:
        root = Path.cwd()
    violations = []
    version_file = root / "VERSION"
    if not version_file.exists():
        return ["VERSION file not found"]
    version = version_file.read_text(encoding="utf-8").strip()
    if not version:
        return ["VERSION file is empty"]
    pyproject_file = root / "pyproject.toml"
    if pyproject_file.exists():
        try:
            with open(pyproject_file, "rb") as f:
                data = tomllib.load(f)
            pv = data.get("project", {}).get("version", "")
            if isinstance(pv, dict) and pv.get("attr") == "VERSION":
                pass  # dynamic version OK
            elif pv != version:
                violations.append(f"pyproject.toml version '{pv}' != VERSION '{version}'")
        except Exception as e:
            violations.append(f"pyproject.toml parse error: {e}")
    else:
        violations.append("pyproject.toml not found")
    readme_file = root / "README.md"
    if readme_file.exists():
        content = readme_file.read_text(encoding="utf-8").lower()
        if version not in content and f"surum: {version}" not in content:
            violations.append(f"README.md does not contain version '{version}'")
    else:
        violations.append("README.md not found")
    return violations


def check_repo_hygiene(root: Path | None = None) -> bool:
    """Scan for forbidden runtime artifacts. Returns True if clean."""
    if root is None:
        root = Path.cwd()
    violations = []
    for item in root.rglob("*"):
        if item.is_dir() and item.name in FORBIDDEN_DIRS and item.parent == root:
            violations.append(f"Forbidden directory: {item.relative_to(root)}")
            continue
        if any(part in HYGIENE_EXCLUDE for part in item.parts):
            continue
        if item.is_file():
            rel_path = str(item.relative_to(root))
            if rel_path == ".env.example":
                continue
            for pattern in FORBIDDEN_REGEX:
                if pattern.search(rel_path):
                    violations.append(f"Forbidden artifact: {rel_path}")
                    break
    return len(violations) == 0


def check_placeholder_code(root: Path | None = None) -> list[str]:
    """Scan for placeholder patterns in non-test code."""
    if root is None:
        root = Path.cwd()
    violations = []
    patterns = [r"\bTODO\b", r"\bFIXME\b", r"^\s*pass\s*$", r"^\s*\.\.\.\s*$", r"^\s*raise\s+NotImplementedError"]
    regexes = [re.compile(p) for p in patterns]
    for py_file in root.rglob("*.py"):
        if any(part in EXCLUDED_DIRS for part in py_file.parts):
            continue
        if "tests" in py_file.parts:
            continue
        try:
            for i, line in enumerate(py_file.read_text(encoding="utf-8").splitlines(), 1):
                for rx in regexes:
                    if rx.search(line):
                        violations.append(f"{py_file.relative_to(root)}:{i}: placeholder code detected")
                        break
        except Exception:
            continue
    return violations


def run_checks(root: Path | None = None) -> int:
    """Run all repo checks. Returns exit code (0=clean, 1=violations)."""
    if root is None:
        root = Path.cwd()
    all_violations = []
    print("[SCAN] Running repo hygiene checks...")
    if not check_repo_hygiene(root):
        all_violations.append("Hygiene violations found")
        print("[FAIL] Hygiene violations found")
    else:
        print("[OK] Hygiene: clean")
    version_violations = check_version_sync(root)
    if version_violations:
        all_violations.extend(version_violations)
        print("[FAIL] Version sync violations:")
        for v in version_violations:
            print(f"  - {v}")
    else:
        print("[OK] Version sync: OK")
    line_violations, max_lines = check_line_limits_with_max(root)
    if line_violations:
        for v in line_violations:
            all_violations.append(f"{v['file']}: {v['lines']} lines")
        print("[FAIL] Line limit violations:")
        for v in line_violations:
            print(f"  - {v['file']}: {v['lines']} lines (max {MAX_LINE_LIMIT})")
    else:
        print(f"[OK] Line limits: OK (max {max_lines} lines)")
    placeholder_violations = check_placeholder_code(root)
    if placeholder_violations:
        all_violations.extend(placeholder_violations)
        print("[FAIL] Placeholder code detected:")
        for v in placeholder_violations:
            print(f"  - {v}")
    else:
        print("[OK] Placeholder code: none")
    if all_violations:
        print(f"\n[TOTAL] Total violations: {len(all_violations)}")
        return 1
    print("\n[OK] All checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(run_checks())
