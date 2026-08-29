"""JUDGE decision engine core implementation."""
from __future__ import annotations

from agent_sdlc.judge import (
    Decision, JudgeContext, JudgeDecision,
    ALLOWED_TOOLS, ALLOWED_ROLES,
)
from agent_sdlc.transitions import RiskLevel, Role, State, validate_transition, TransitionRequest


def judge_decide_impl(context: JudgeContext) -> JudgeDecision:
    """Core JUDGE decision logic."""
    reasons = []
    required_approvals = []
    conditions = []

    if context.role.value not in ALLOWED_ROLES:
        return JudgeDecision(
            decision=Decision.DENY,
            reasons=[f"Unknown role: {context.role.value}"],
            required_approvals=[],
        )

    for tool in context.tools_requested:
        if tool not in ALLOWED_TOOLS:
            return JudgeDecision(
                decision=Decision.DENY,
                reasons=[f"Unknown tool requested: {tool}"],
                required_approvals=[],
            )

    if context.secrets_requested and context.risk_level == RiskLevel.LOW:
        return JudgeDecision(
            decision=Decision.ESCALATE,
            reasons=["Secret access requested for low risk task"],
            required_approvals=["security_review"],
        )

    if context.network_access and context.risk_level == RiskLevel.LOW:
        return JudgeDecision(
            decision=Decision.ESCALATE,
            reasons=["Network access requested for low risk task"],
            required_approvals=["security_review"],
        )

    transition_req = TransitionRequest(
        current_state=context.current_state,
        target_state=context.proposed_state,
        role=context.role,
        risk_level=context.risk_level,
        human_approval=context.human_approval,
    )
    transition_result = validate_transition(transition_req)

    if not transition_result.allowed:
        return JudgeDecision(
            decision=Decision.DENY,
            reasons=[transition_result.reason],
            required_approvals=transition_result.required_approvals,
        )

    required_approvals.extend(transition_result.required_approvals)

    if context.risk_level == RiskLevel.CRITICAL:
        if not context.human_approval:
            return JudgeDecision(
                decision=Decision.DENY,
                reasons=["Critical risk requires human approval"],
                required_approvals=["human_approval"],
            )
        if not context.security_review_done:
            return JudgeDecision(
                decision=Decision.ESCALATE,
                reasons=["Critical risk requires security review"],
                required_approvals=["security_review"],
            )
        return JudgeDecision(
            decision=Decision.ALLOW,
            reasons=["Critical risk approved with all required reviews"],
            required_approvals=["human_approval", "security_review"],
            conditions=["monitor_deployment", "rollback_ready"],
        )

    if context.risk_level == RiskLevel.HIGH:
        if not context.human_approval and context.proposed_state in (State.STAGED, State.DEPLOYED):
            return JudgeDecision(
                decision=Decision.ESCALATE,
                reasons=["High risk requires human approval for staging/deployment"],
                required_approvals=["human_approval"],
            )
        if not context.security_review_done:
            return JudgeDecision(
                decision=Decision.ESCALATE,
                reasons=["High risk requires security review"],
                required_approvals=["security_review"],
            )
        return JudgeDecision(
            decision=Decision.ALLOW,
            reasons=["High risk approved with reviews"],
            required_approvals=required_approvals,
            conditions=["monitor_deployment"],
        )

    if context.risk_level == RiskLevel.MEDIUM:
        if context.proposed_state == State.DEPLOYED and not context.human_approval:
            return JudgeDecision(
                decision=Decision.ESCALATE,
                reasons=["Medium risk deployment requires human approval"],
                required_approvals=["human_approval"],
            )
        return JudgeDecision(
            decision=Decision.ALLOW,
            reasons=["Medium risk allowed"],
            required_approvals=required_approvals,
        )

    return JudgeDecision(
        decision=Decision.ALLOW,
        reasons=["Low risk allowed"],
        required_approvals=required_approvals,
    )
