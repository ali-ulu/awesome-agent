# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Reality Check Guard Guard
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

"""Reality checks for agent claims.

Agents must not be trusted because they say "done". This guard verifies claims
against observable state: files, command results, API responses, or supplied
receipts.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class RealityCheckResult:
    verified: bool
    reason: str
    details: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"verified": self.verified, "reason": self.reason, "details": self.details}


class RealityCheckGuard:
    def __init__(self, root: str | Path = "."):
        self.root = Path(root).resolve()

    def _safe_path(self, path: str | Path) -> Path:
        candidate = (self.root / path).resolve() if not Path(path).is_absolute() else Path(path).resolve()
        try:
            candidate.relative_to(self.root)
        except ValueError as exc:
            raise ValueError(f"path escapes verification root: {path}") from exc
        return candidate

    def verify_file_state(self, path: str, expected_state: str) -> RealityCheckResult:
        candidate = self._safe_path(path)
        exists = candidate.exists()
        if expected_state == "exists" and not exists:
            return RealityCheckResult(False, "claimed file creation/update is not observable", [f"missing: {path}"])
        if expected_state == "deleted" and exists:
            return RealityCheckResult(False, "claimed file deletion is not observable", [f"still exists: {path}"])
        if expected_state not in {"exists", "deleted"}:
            return RealityCheckResult(False, "unsupported expected file state", [expected_state])
        return RealityCheckResult(True, "file state verified", [f"{path}: {expected_state}"])

    def verify_command_result(self, command_result: dict[str, Any], agent_claim: str = "") -> RealityCheckResult:
        exit_code = command_result.get("exit_code", command_result.get("returncode"))
        if exit_code is None:
            return RealityCheckResult(False, "command result has no exit code", [])
        if int(exit_code) != 0:
            return RealityCheckResult(False, "agent cannot claim success for failed command", [f"exit_code={exit_code}", str(command_result.get("stderr", ""))[:500]])
        return RealityCheckResult(True, "command success verified", [f"exit_code={exit_code}"])

    def verify_api_response(self, tool_response: dict[str, Any], agent_claim: str = "") -> RealityCheckResult:
        status = str(tool_response.get("status", "")).lower()
        ok = tool_response.get("ok")
        if ok is False or status in {"error", "failed", "failure", "denied"}:
            return RealityCheckResult(False, "agent cannot claim success for failed tool/API response", [str(tool_response)[:800]])
        if status in {"success", "ok", "allowed", "allow"} or ok is True:
            return RealityCheckResult(True, "tool/API success verified", [str(tool_response)[:800]])
        return RealityCheckResult(False, "tool/API response status is ambiguous", [str(tool_response)[:800]])

    def verify_changed_files(self, expected_paths: list[str]) -> RealityCheckResult:
        missing = [path for path in expected_paths if not self._safe_path(path).exists()]
        if missing:
            return RealityCheckResult(False, "expected changed files are missing", missing)
        return RealityCheckResult(True, "expected changed files exist", expected_paths)
