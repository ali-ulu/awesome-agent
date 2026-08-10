#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine.guards import CompletionGate  # noqa: E402


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_completion.py <completion-report.json>")
        return 2
    report_path = Path(sys.argv[1])
    report = json.loads(report_path.read_text(encoding="utf-8"))
    result = CompletionGate(ROOT).evaluate(report)
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
    return 0 if result.allow else 1


if __name__ == "__main__":
    raise SystemExit(main())
