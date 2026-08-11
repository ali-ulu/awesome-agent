# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Test Protocol Engine Tests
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

import json
from pathlib import Path
import unittest

from engine.protocol_engine import JudgeEngine
from tests.fixtures import VALID_HANDOVER, make_handover


class JudgeEngineTests(unittest.TestCase):
    def test_allows_valid_transition(self):
        decision = JudgeEngine().decide(make_handover())
        self.assertEqual(decision.decision, "ALLOW")
        self.assertIsNotNone(decision.verification_hash)

    def test_denies_invalid_transition(self):
        bad = make_handover(
            target_agent={"agent_id": "OPS-Agent-01", "agent_type": "OPS"},
            state={"from": "DESIGNED", "to": "DEPLOYED"},
        )
        decision = JudgeEngine().decide(bad)
        self.assertEqual(decision.decision, "DENY")

    def test_denies_budget_exceeded(self):
        governance = dict(VALID_HANDOVER["governance"], token_budget_used=999999)
        bad = make_handover(governance=governance)
        decision = JudgeEngine().decide(bad)
        self.assertEqual(decision.decision, "DENY")

    def test_example_uses_canonical_handover_shape(self):
        example = json.loads(
            Path("examples/a2a-handoff-example.json").read_text(encoding="utf-8")
        )
        self.assertEqual(example["@type"], "AgentTaskHandover")
        self.assertIn("@context", example)
        self.assertIn("previous_agent", example)
        self.assertIn("target_agent", example)
        self.assertNotIn("from_agent", example)
        self.assertNotIn("to_agent", example)
        self.assertNotIn("schema_version", example)

    def test_schema_matches_canonical_handover_shape(self):
        schema = json.loads(
            Path("schemas/handoff.schema.json").read_text(encoding="utf-8")
        )
        self.assertEqual(schema["title"], "AgentTaskHandover")
        self.assertEqual(
            schema["required"],
            [
                "@context",
                "@type",
                "task_id",
                "previous_agent",
                "target_agent",
                "state",
                "payload",
                "governance",
                "evidence",
                "timestamp",
            ],
        )
        self.assertEqual(schema["properties"]["@type"]["const"], "AgentTaskHandover")
        self.assertEqual(
            schema["properties"]["previous_agent"]["required"],
            ["agent_id", "agent_type", "signature"],
        )
        self.assertEqual(
            schema["properties"]["target_agent"]["required"],
            ["agent_id", "agent_type"],
        )


if __name__ == "__main__":
    unittest.main()
