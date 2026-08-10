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
