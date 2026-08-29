"""Role permissions matrix and crew profiles."""
from __future__ import annotations

try:
    from agent_sdlc.transitions import Role
except ImportError:
    from transitions import Role


# Role permissions matrix
ROLE_PERMISSIONS: dict[Role, dict[str, bool]] = {
    Role.HUMAN_OWNER: {
        "defines_scope": True,
        "writes_code": False,
        "write_code": False,
        "writes_tests": False,
        "review": False,
        "approve": True,
        "approves_high_risk": True,
        "approves_release": True,
        "can_deploy": False,
    },
    Role.PLANNER: {
        "defines_scope": True,
        "writes_code": False,
        "write_code": False,
        "writes_tests": True,
        "review": False,
        "approve": False,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.ARCHITECT: {
        "defines_scope": True,
        "writes_code": False,
        "write_code": False,
        "writes_tests": True,
        "review": True,
        "approve": True,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.IMPLEMENTER: {
        "defines_scope": False,
        "writes_code": True,
        "write_code": True,
        "writes_tests": True,
        "review": False,
        "approve": False,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.TESTER: {
        "defines_scope": False,
        "writes_code": True,
        "write_code": True,
        "writes_tests": True,
        "review": True,
        "approve": False,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.REVIEWER: {
        "defines_scope": False,
        "writes_code": False,
        "write_code": False,
        "writes_tests": False,
        "review": True,
        "approve": False,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.SECURITY: {
        "defines_scope": True,
        "writes_code": True,
        "write_code": True,
        "writes_tests": True,
        "review": True,
        "approve": True,
        "approves_high_risk": True,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.JUDGE: {
        "defines_scope": False,
        "writes_code": False,
        "write_code": False,
        "writes_tests": False,
        "review": False,
        "approve": True,
        "approves_high_risk": True,
        "approves_release": False,
        "can_deploy": False,
    },
    Role.RELEASE_OPS: {
        "defines_scope": True,
        "writes_code": True,
        "write_code": True,
        "writes_tests": True,
        "review": True,
        "approve": True,
        "approves_high_risk": False,
        "approves_release": True,
        "can_deploy": True,
    },
    Role.AUDIT: {
        "defines_scope": False,
        "writes_code": False,
        "write_code": False,
        "writes_tests": True,
        "review": True,
        "approve": False,
        "approves_high_risk": False,
        "approves_release": False,
        "can_deploy": False,
    },
}


# Risk-based crew profiles
CREW_PROFILES: dict[str, list[Role]] = {
    "lite": [
        Role.HUMAN_OWNER,
        Role.PLANNER,
        Role.TESTER,
    ],
    "standard": [
        Role.HUMAN_OWNER,
        Role.PLANNER,
        Role.ARCHITECT,
        Role.IMPLEMENTER,
        Role.TESTER,
        Role.REVIEWER,
        Role.RELEASE_OPS,
    ],
    "controlled": [
        Role.HUMAN_OWNER,
        Role.PLANNER,
        Role.ARCHITECT,
        Role.IMPLEMENTER,
        Role.TESTER,
        Role.REVIEWER,
        Role.SECURITY,
        Role.JUDGE,
        Role.RELEASE_OPS,
        Role.AUDIT,
    ],
}


def get_crew_profile(profile_name: str) -> list[Role]:
    """Get roles for a crew profile."""
    return CREW_PROFILES.get(profile_name.lower(), CREW_PROFILES["standard"])


def can_role_write_code(role: Role) -> bool:
    """Check if role can write production code."""
    return ROLE_PERMISSIONS.get(role, {}).get("writes_code", False)


def can_role_write_tests(role: Role) -> bool:
    """Check if role can write tests."""
    return ROLE_PERMISSIONS.get(role, {}).get("writes_tests", False)


def can_role_approve_release(role: Role) -> bool:
    """Check if role can approve release."""
    return ROLE_PERMISSIONS.get(role, {}).get("approves_release", False)


def can_role_deploy(role: Role) -> bool:
    """Check if role can deploy."""
    return ROLE_PERMISSIONS.get(role, {}).get("can_deploy", False)


def role_can_approve_high_risk(role: Role) -> bool:
    """Check if role can approve high risk actions."""
    return ROLE_PERMISSIONS.get(role, {}).get("approves_high_risk", False)
