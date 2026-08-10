#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Validate Completion Validator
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
