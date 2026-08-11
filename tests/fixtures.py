# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Shared Test Fixtures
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

"""Shared builders and helpers for the test suite.

These exist to remove duplicated dict-literal setup that was previously
copy-pasted across test files (a valid handover, a valid completion report,
a temp directory with files written into it).
"""
from __future__ import annotations

import contextlib
import copy
import tempfile
from pathlib import Path
from typing import Any, Iterator

VALID_HANDOVER: dict[str, Any] = {
    "@context": "https://awesome-agent-sdlc.org/schemas/v1/context.jsonld",
    "@type": "AgentTaskHandover",
    "task_id": "task_1",
    "previous_agent": {
        "agent_id": "ARC-Agent-04",
        "agent_type": "ARCHITECT",
        "signature": "dummy",
    },
    "target_agent": {
        "agent_id": "DEV-Agent-12",
        "agent_type": "DEVELOPER",
    },
    "state": {"from": "DESIGNED", "to": "EXECUTED"},
    "payload": {
        "artifact_refs": ["architecture/adr-001.md"],
        "summary": "Ready.",
    },
    "governance": {
        "risk_level": "medium",
        "token_budget_allocated": 50000,
        "token_budget_used": 1000,
        "max_retry_limit": 3,
        "retry_count": 0,
        "human_intervention_required": False,
    },
    "evidence": {"tests_run": [], "changed_files": [], "known_issues": []},
    "timestamp": "2026-06-14T14:50:00Z",
}

VALID_COMPLETION_REPORT: dict[str, Any] = {
    "task_id": "t1",
    "agent_id": "developer-01",
    "summary": "implemented ok",
    "changed_files": [],
    "tests_run": ["python -m unittest"],
    "test_result": "passed",
    "limitations": [],
    "evidence": [{"type": "file", "value": "src/ok.py"}],
}


def make_handover(**overrides: Any) -> dict[str, Any]:
    """Return a deep copy of a canonical valid handover, with overrides applied.

    Nested overrides (e.g. governance fields) should be passed as full
    replacement dicts, matching how the callers already used dict(VALID)
    plus a replaced sub-dict.
    """
    handover = copy.deepcopy(VALID_HANDOVER)
    handover.update(overrides)
    return handover


def make_completion_report(**overrides: Any) -> dict[str, Any]:
    """Return a deep copy of a canonical valid completion report, with overrides applied."""
    report = copy.deepcopy(VALID_COMPLETION_REPORT)
    report.update(overrides)
    return report


@contextlib.contextmanager
def temp_project(files: dict[str, str] | None = None) -> Iterator[Path]:
    """Create a temporary directory, optionally pre-populated with files.

    `files` maps relative path -> content; parent directories are created
    as needed. Replaces the repeated
    `tempfile.TemporaryDirectory()` + manual `mkdir`/`write_text` pattern.
    """
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel_path, content in (files or {}).items():
            full_path = root / rel_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content, encoding="utf-8")
        yield root
