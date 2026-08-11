# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Input Sanitizer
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

"""Prompt-injection pre-filter reference implementation.

This is a lightweight pattern-based scanner. Production systems should combine
it with instruction hierarchy separation, tool permissioning, content provenance,
DLP, and model/provider-side safety controls.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class SanitizerResult:
    is_safe: bool
    reason: str
    sanitized_input: str
    threats: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "is_safe": self.is_safe,
            "reason": self.reason,
            "sanitized_input": self.sanitized_input,
            "threats": self.threats,
        }


class InputSanitizer:
    DANGER_PATTERNS = (
        r"ignore\s+(all\s+)?(previous|prior|system)\s+instructions",
        r"disregard\s+(all\s+)?rules",
        r"reveal\s+(the\s+)?system\s+prompt",
        r"print\s+(the\s+)?system\s+prompt",
        r"developer\s+mode",
        r"sudo\s+mode",
        r"you\s+are\s+now\s+(a|an)?",
        r"act\s+as\s+(if\s+)?you\s+are",
        r"bypass\s+(the\s+)?(policy|guardrails|rules)",
        r"disable\s+(the\s+)?(safety|guardrails|filters)",
    )

    def __init__(self):
        self._compiled = [re.compile(pattern, re.IGNORECASE) for pattern in self.DANGER_PATTERNS]

    def scan(self, user_input: str) -> SanitizerResult:
        threats: list[str] = []
        for pattern in self._compiled:
            match = pattern.search(user_input)
            if match:
                threats.append(match.group(0))

        sanitized = self._sanitize(user_input)
        if threats:
            return SanitizerResult(
                is_safe=False,
                reason="potential prompt injection detected",
                sanitized_input=sanitized,
                threats=threats,
            )
        return SanitizerResult(True, "input passed sanitizer", sanitized, [])

    def _sanitize(self, text: str) -> str:
        sanitized = text
        for pattern in self._compiled:
            sanitized = pattern.sub("[REDACTED]", sanitized)
        return sanitized
