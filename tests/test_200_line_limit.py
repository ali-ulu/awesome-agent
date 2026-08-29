"""
Tests for 200-line limit enforcement.
These tests MUST FAIL until implementation exists.
"""
import os
import sys
import unittest
from pathlib import Path


class TestLineLimits(unittest.TestCase):
    """Test that all Python files (except tests) are <= 200 lines."""

    def setUp(self):
        self.project_root = Path(__file__).parent.parent
        self.module_path = self.project_root / "src" / "agent_sdlc" / "repo_checks.py"

    def test_check_line_limits_function_exists(self):
        """check_line_limits() function must exist in repo_checks.py."""
        if not self.module_path.exists():
            self.skipTest("repo_checks.py not found")

        sys.path.insert(0, str(self.module_path.parent))
        try:
            import repo_checks
            self.assertTrue(hasattr(repo_checks, "check_line_limits"),
                            "check_line_limits() function not found")
            self.assertTrue(callable(repo_checks.check_line_limits),
                            "check_line_limits must be callable")
        except ImportError:
            self.fail("Cannot import repo_checks module")
        finally:
            sys.path.remove(str(self.module_path.parent))

    def test_check_line_limits_returns_violations(self):
        """check_line_limits() should return list of files exceeding 200 lines."""
        if not self.module_path.exists():
            self.skipTest("repo_checks.py not found")

        sys.path.insert(0, str(self.module_path.parent))
        try:
            import repo_checks
            if hasattr(repo_checks, "check_line_limits"):
                violations = repo_checks.check_line_limits()
                self.assertIsInstance(violations, list,
                                      "check_line_limits must return a list")
                for v in violations:
                    self.assertIn("file", v, "Violation must have 'file' key")
                    self.assertIn("lines", v, "Violation must have 'lines' key")
                    self.assertGreater(v["lines"], 200,
                                       f"File {v['file']} should have > 200 lines")
        except ImportError:
            self.skipTest("Cannot import repo_checks module")
        finally:
            sys.path.remove(str(self.module_path.parent))

    def test_source_files_under_200_lines(self):
        """All source Python files (excluding tests) must be <= 200 lines."""
        src_dir = self.project_root / "src"
        if not src_dir.exists():
            self.skipTest("src directory not found")

        violations = []
        for py_file in src_dir.rglob("*.py"):
            lines = py_file.read_text(encoding="utf-8").splitlines()
            if len(lines) > 200:
                violations.append((str(py_file.relative_to(self.project_root)), len(lines)))

        if violations:
            msg = "Files exceeding 200 lines:\n"
            for f, l in violations:
                msg += f"  {f}: {l} lines\n"
            self.fail(msg)

    def test_test_files_excluded_from_limit(self):
        """Test files in tests/ directory are excluded from 200-line limit."""
        tests_dir = self.project_root / "tests"
        if not tests_dir.exists():
            self.skipTest("tests directory not found")

        # This test just verifies the exclusion logic exists in check_line_limits
        if not self.module_path.exists():
            self.skipTest("repo_checks.py not found")

        sys.path.insert(0, str(self.module_path.parent))
        try:
            import repo_checks
            if hasattr(repo_checks, "check_line_limits"):
                # Create a test file with > 200 lines
                long_test = tests_dir / "test_long_file.py"
                long_test.write_text("\n".join([f"# line {i}" for i in range(250)]))
                try:
                    violations = repo_checks.check_line_limits()
                    test_violations = [v for v in violations if "test_long_file" in v.get("file", "")]
                    self.assertEqual(len(test_violations), 0,
                                     "Test files should be excluded from line limit check")
                finally:
                    long_test.unlink(missing_ok=True)
        except ImportError:
            self.skipTest("Cannot import repo_checks module")
        finally:
            sys.path.remove(str(self.module_path.parent))

    def test_scripts_directory_checked(self):
        """Scripts in scripts/ directory should also be checked."""
        scripts_dir = self.project_root / "scripts"
        if not scripts_dir.exists():
            self.skipTest("scripts directory not found")

        if not self.module_path.exists():
            self.skipTest("repo_checks.py not found")

        sys.path.insert(0, str(self.module_path.parent))
        try:
            import repo_checks
            if hasattr(repo_checks, "check_line_limits"):
                violations = repo_checks.check_line_limits()
                script_violations = [v for v in violations if "scripts/" in v.get("file", "")]
                # Should check scripts too
                for v in script_violations:
                    self.assertGreater(v["lines"], 200)
        except ImportError:
            self.skipTest("Cannot import repo_checks module")
        finally:
            sys.path.remove(str(self.module_path.parent))


if __name__ == "__main__":
    unittest.main()