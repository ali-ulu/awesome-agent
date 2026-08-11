# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Completion Gate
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

"""Composite guard for preventing false completion claims."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .code_quality_guard import CodeQualityGuard
from .evidence_guard import EvidenceGuard
from .reality_check_guard import RealityCheckGuard


@dataclass
class CompletionGateResult:
    allow: bool
    reason: str
    checks: dict[str, dict[str, Any]] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {"allow": self.allow, "reason": self.reason, "checks": self.checks}


class CompletionGate:
    """Gate that blocks "done" unless evidence, code quality, and reality checks pass."""

    def __init__(self, root: str | Path = "."):
        self.root = Path(root).resolve()
        self.quality = CodeQualityGuard()
        self.evidence = EvidenceGuard()
        self.reality = RealityCheckGuard(self.root)

    def evaluate(self, completion_report: dict[str, Any]) -> CompletionGateResult:
        checks: dict[str, dict[str, Any]] = {}
        evidence_result = self.evidence.validate_completion_report(completion_report)
        checks["evidence"] = evidence_result.to_dict()
        if not evidence_result.valid:
            return CompletionGateResult(False, "DENY: missing evidence for completion", checks)

        changed_files = completion_report.get("changed_files", [])
        if changed_files:
            reality_result = self.reality.verify_changed_files(changed_files)
            checks["changed_files"] = reality_result.to_dict()
            if not reality_result.verified:
                return CompletionGateResult(False, "DENY: claimed changed files are not observable", checks)

        python_files: dict[str, str] = {}
        for rel in changed_files:
            if str(rel).endswith(".py"):
                path = (self.root / rel).resolve()
                if path.exists():
                    python_files[rel] = path.read_text(encoding="utf-8")

        code_issues: list[str] = []
        for rel, content in python_files.items():
            result = self.quality.validate_python(content, path=rel)
            checks[f"code_quality:{rel}"] = result.to_dict()
            if not result.valid:
                code_issues.extend([f"{rel}: {detail}" for detail in result.details])

        if code_issues:
            return CompletionGateResult(False, "DENY: incomplete/skeleton code detected", checks)

        return CompletionGateResult(True, "ALLOW: completion claim is evidence-backed and observable", checks)
