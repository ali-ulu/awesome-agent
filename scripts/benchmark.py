#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Performance Benchmarks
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

"""Micro-benchmarks for the hot paths in engine/: JUDGE decisions, code
quality scanning, and completion-gate evaluation.

This is a developer tool, not a CI gate: it prints wall-clock timings so a
maintainer can spot performance regressions after changing engine/ code.
There is no pass/fail threshold, because a fixed threshold on unknown
hardware would just be a number nobody can trust -- run it before and after
a change and compare instead.

Usage:
    python3 scripts/benchmark.py [--iterations N]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
import time
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine.guards import CodeQualityGuard, CompletionGate  # noqa: E402
from engine.protocol_engine import JudgeEngine  # noqa: E402

SAMPLE_HANDOVER = {
    "@context": "https://awesome-agent-sdlc.org/schemas/v1/context.jsonld",
    "@type": "AgentTaskHandover",
    "task_id": "bench-task",
    "previous_agent": {"agent_id": "ARC-1", "agent_type": "ARCHITECT", "signature": "dummy"},
    "target_agent": {"agent_id": "DEV-1", "agent_type": "DEVELOPER"},
    "state": {"from": "DESIGNED", "to": "EXECUTED"},
    "payload": {"artifact_refs": ["architecture/adr-001.md"], "summary": "Ready."},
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

SAMPLE_CODE = """
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


class Calculator:
    def __init__(self, start=0):
        self.value = start

    def apply(self, op, operand):
        if op == "add":
            self.value = add(self.value, operand)
        elif op == "subtract":
            self.value = subtract(self.value, operand)
        else:
            raise ValueError(f"unknown op: {op}")
        return self.value
"""


def timed(fn: Callable[[], object], iterations: int) -> tuple[float, float]:
    start = time.perf_counter()
    for _ in range(iterations):
        fn()
    elapsed = time.perf_counter() - start
    return elapsed, elapsed / iterations


def bench_judge_engine(iterations: int) -> tuple[float, float]:
    engine = JudgeEngine()
    return timed(lambda: engine.decide(SAMPLE_HANDOVER), iterations)


def bench_code_quality_guard(iterations: int) -> tuple[float, float]:
    guard = CodeQualityGuard()
    return timed(lambda: guard.validate_python(SAMPLE_CODE), iterations)


def bench_completion_gate(iterations: int) -> tuple[float, float]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        (root / "src" / "sample.py").write_text(SAMPLE_CODE, encoding="utf-8")
        gate = CompletionGate(root)
        report = {
            "task_id": "bench-task",
            "agent_id": "developer-01",
            "summary": "benchmark run",
            "changed_files": ["src/sample.py"],
            "tests_run": ["python -m unittest"],
            "test_result": "passed",
            "limitations": [],
            "evidence": [{"type": "file", "value": "src/sample.py"}],
        }
        return timed(lambda: gate.evaluate(report), iterations)


BENCHMARKS: list[tuple[str, Callable[[int], tuple[float, float]]]] = [
    ("JudgeEngine.decide", bench_judge_engine),
    ("CodeQualityGuard.validate_python", bench_code_quality_guard),
    ("CompletionGate.evaluate", bench_completion_gate),
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations", type=int, default=1000, help="iterations per benchmark (default: 1000)")
    args = parser.parse_args(argv)

    header = f"{'Benchmark':<38}{'iterations':>12}{'total (s)':>12}{'mean (ms)':>12}"
    print(header)
    print("-" * len(header))
    for name, fn in BENCHMARKS:
        total, mean = fn(args.iterations)
        print(f"{name:<38}{args.iterations:>12}{total:>12.4f}{mean * 1000:>12.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
