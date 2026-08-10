# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC -   Init  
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

"""Runtime guard helpers for Awesome Agent SDLC.

These guards are intentionally small reference implementations. They are not a
complete security product. Use them as CI hooks, pre-merge checks, or examples
for stricter organization-specific gates.
"""

from .code_quality_guard import CodeQualityGuard
from .input_sanitizer import InputSanitizer
from .reality_check_guard import RealityCheckGuard
from .evidence_guard import EvidenceGuard
from .completion_gate import CompletionGate

__all__ = [
    "CodeQualityGuard",
    "InputSanitizer",
    "RealityCheckGuard",
    "EvidenceGuard",
    "CompletionGate",
]
