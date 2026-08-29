"""JUDGE decision engine: ALLOW / DENY / ESCALATE."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

try:
    from agent_sdlc.transitions import RiskLevel, Role, State
except ImportError:
    from transitions import RiskLevel, Role, State


class Decision(str, Enum):
    """JUDGE decision outcomes."""
    ALLOW = "ALLOW"
    DENY = "DENY"
    ESCALATE = "ESCALATE"


@dataclass
class JudgeContext:
    """Context for JUDGE decision."""
    task_id: str
    current_state: State
    proposed_state: State
    role: Role
    risk_level: RiskLevel
    scope_files: list[str] = field(default_factory=list)
    tools_requested: list[str] = field(default_factory=list)
    secrets_requested: list[str] = field(default_factory=list)
    network_access: bool = False
    human_approval: bool = False
    security_review_done: bool = False
    previous_decisions: list[str] = field(default_factory=list)


@dataclass
class JudgeDecision:
    """JUDGE decision output."""
    decision: Decision
    reasons: list[str]
    required_approvals: list[str] = field(default_factory=list)
    conditions: list[str] = field(default_factory=list)
    audit_trail: dict = field(default_factory=dict)


ALLOWED_TOOLS = {
    "read", "write", "edit", "bash", "glob", "grep", "task",
    "python", "pytest", "git", "docker", "kubectl",
}

ALLOWED_ROLES = {r.value for r in Role}


def judge_from_dict(data: dict) -> JudgeDecision:
    """Build JudgeContext from dict and return decision."""
    from agent_sdlc.judge_engine import judge_decide_impl
    risk_str = data.get("risk_level", "low")
    risk_level = RiskLevel[risk_str.upper()] if risk_str.upper() in RiskLevel.__members__ else RiskLevel.LOW
    current_str = data.get("current_state", "DRAFT")
    current_state = State[current_str] if current_str in State.__members__ else State.DRAFT
    proposed_str = data.get("proposed_state", "PROPOSED")
    proposed_state = State[proposed_str] if proposed_str in State.__members__ else State.PROPOSED
    role_str = data.get("role", "Planner")
    role = Role(role_str) if role_str in {r.value for r in Role} else Role.PLANNER

    ctx = JudgeContext(
        task_id=data.get("task_id", ""),
        current_state=current_state,
        proposed_state=proposed_state,
        role=role,
        risk_level=risk_level,
        scope_files=data.get("scope_files", []),
        tools_requested=data.get("tools_requested", []),
        secrets_requested=data.get("secrets_requested", []),
        network_access=data.get("network_access", False),
        human_approval=data.get("human_approval", data.get("human_approved", False)),
        security_review_done=data.get("security_review_done", False),
    )
    return judge_decide_impl(ctx)


def judge_decide(risk_level: str = "low", context: dict | None = None, **kwargs) -> dict:
    """Main entry point for tests - returns dict with decision, reason, risk_level."""
    ctx = context or {}
    ctx.update(kwargs)
    ctx["risk_level"] = risk_level
    decision = judge_from_dict(ctx)
    tools_requested = ctx.get("tools_requested", [])
    tool = ctx.get("tool")
    if tool:
        tools_requested = [tool]
    for t in tools_requested:
        if t not in ALLOWED_TOOLS:
            return {"decision": Decision.DENY.value, "reason": f"Unknown tool requested: {t}", "risk_level": risk_level}
    role_str = ctx.get("role", "Planner")
    if role_str not in ALLOWED_ROLES and role_str != "Planner":
        return {"decision": Decision.ESCALATE.value, "reason": f"Unknown role: {role_str}", "risk_level": risk_level}
    return {"decision": decision.decision.value, "reason": decision.reasons[0] if decision.reasons else "", "risk_level": risk_level}
