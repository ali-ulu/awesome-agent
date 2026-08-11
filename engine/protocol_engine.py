# SPDX-License-Identifier: AGPL-3.0-or-later
# Awesome Agent SDLC - Protocol Engine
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

import argparse
import hashlib
import hmac
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ALLOWED_TRANSITIONS = {
    ("DRAFT", "REQUIREMENTS", "PROPOSED"),
    ("PROPOSED", "ARCHITECT", "DESIGNED"),
    ("DESIGNED", "DEVELOPER", "EXECUTED"),
    ("EXECUTED", "TESTER", "VERIFIED"),
    ("VERIFIED", "JUDGE", "STAGED"),
    ("STAGED", "OPS", "DEPLOYED"),
}

HIGH_RISK_LEVELS = {"high", "critical"}

@dataclass
class JudgeDecision:
    decision: str
    reason: str
    verification_hash: Optional[str]
    required_actions: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def canonical_json(data: Any) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_hash(data: Any) -> str:
    return "sha256:" + hashlib.sha256(canonical_json(data).encode("utf-8")).hexdigest()


def verify_hmac_signature(data: Dict[str, Any], signature: str, secret: str) -> bool:
    data_without_sig = json.loads(json.dumps(data))
    try:
        data_without_sig["previous_agent"]["signature"] = None
    except Exception:
        pass
    expected = hmac.new(secret.encode("utf-8"), canonical_json(data_without_sig).encode("utf-8"), hashlib.sha256).hexdigest()
    normalized = signature.replace("hmac-sha256:", "")
    return hmac.compare_digest(expected, normalized)


class JudgeEngine:
    def __init__(self, hmac_secret: Optional[str] = None):
        self.hmac_secret = hmac_secret

    def decide(self, handoff: Dict[str, Any]) -> JudgeDecision:
        errors: List[str] = []
        actions: List[str] = []

        prev = handoff.get("previous_agent", {})
        target = handoff.get("target_agent", {})
        state = handoff.get("state", {})
        governance = handoff.get("governance", {})

        from_state = state.get("from")
        to_state = state.get("to")
        actor_role = prev.get("agent_type")
        target_role = target.get("agent_type")
        signature = prev.get("signature")

        if not handoff.get("task_id"):
            errors.append("Missing task_id.")
        if not actor_role:
            errors.append("Missing previous_agent.agent_type.")
        if not target_role:
            errors.append("Missing target_agent.agent_type.")
        if not from_state or not to_state:
            errors.append("Missing state.from or state.to.")
        if not signature:
            errors.append("Missing previous_agent.signature.")

        if signature and self.hmac_secret:
            if not verify_hmac_signature(handoff, signature, self.hmac_secret):
                errors.append("Invalid HMAC signature.")

        transition = (from_state, target_role, to_state)
        if from_state and to_state and target_role and transition not in ALLOWED_TRANSITIONS:
            errors.append(f"Invalid transition: {from_state} --{target_role}--> {to_state}.")

        allocated = governance.get("token_budget_allocated")
        used = governance.get("token_budget_used", 0)
        if allocated is not None and used is not None and used > allocated:
            errors.append("Token budget exceeded.")

        max_retry = governance.get("max_retry_limit")
        retry_count = governance.get("retry_count", 0)
        if max_retry is not None and retry_count is not None and retry_count > max_retry:
            errors.append("Retry limit exceeded.")

        risk_level = str(handoff.get("risk_level") or governance.get("risk_level") or "").lower()
        human_required = governance.get("human_intervention_required", False)
        if risk_level in HIGH_RISK_LEVELS and not human_required and to_state in {"STAGED", "DEPLOYED"}:
            return JudgeDecision(
                decision="ESCALATE",
                reason="High-risk staging/deployment requires human intervention.",
                verification_hash=sha256_hash(handoff),
                required_actions=["obtain_human_approval"]
            )

        if errors:
            actions.append("rollback_or_rework")
            return JudgeDecision(
                decision="DENY",
                reason="; ".join(errors),
                verification_hash=None,
                required_actions=actions,
            )

        return JudgeDecision(
            decision="ALLOW",
            reason=f"Valid {from_state}->{to_state} handoff to {target_role}.",
            verification_hash=sha256_hash(handoff),
            required_actions=[],
        )


def load_json(path: str) -> Dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate an Agent SDLC handoff with the JUDGE protocol engine.")
    parser.add_argument("handoff", help="Path to handoff JSON file")
    parser.add_argument("--hmac-secret", default=None, help="Optional HMAC secret for signature validation")
    args = parser.parse_args(argv)

    handoff = load_json(args.handoff)
    decision = JudgeEngine(hmac_secret=args.hmac_secret).decide(handoff)
    print(json.dumps(decision.to_dict(), indent=2, ensure_ascii=False))
    return 0 if decision.decision == "ALLOW" else 1


if __name__ == "__main__":
    raise SystemExit(main())
