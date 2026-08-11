# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Scripts Integration Tests
# Copyright (C) 2026 Awesome Agent SDLC contributors
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""End-to-end tests that run the scripts/ CLIs as subprocesses against the
real examples/, mirroring the checks the CI workflow (validate.yml) runs."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


class ScriptsIntegrationTests(unittest.TestCase):
    def test_validate_repo_passes_on_real_repo(self):
        result = run("scripts/validate_repo.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Repository contract validation passed.", result.stdout)

    def test_validate_handoff_allows_valid_example(self):
        result = run("scripts/validate_handoff.py", "examples/a2a-handoff-example.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validate_handoff_denies_invalid_transition(self):
        result = run("scripts/validate_handoff.py", "examples/invalid-transition-example.json")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validate_completion_allows_good_report(self):
        result = run("scripts/validate_completion.py", "examples/completion-report-example.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validate_completion_denies_bad_report(self):
        result = run("scripts/validate_completion.py", "examples/bad-completion-report-example.json")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
