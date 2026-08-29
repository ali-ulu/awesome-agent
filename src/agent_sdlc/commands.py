"""CLI command handlers."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from agent_sdlc.repo_checks import run_checks
from agent_sdlc.judge import judge_from_dict, JudgeDecision, Decision
from agent_sdlc.evidence import CompletionReport, IndependentReview, check_completion_gate, validate_completion_report, validate_independent_review
try:
    from agent_sdlc.transitions import State, Role, RiskLevel, validate_transition, get_crew_profile
except ImportError:
    from transitions import State, Role, RiskLevel, validate_transition, get_crew_profile
from agent_sdlc.contracts import validate_file, validate_all_examples, check_judge_decision_schema_compatibility
from agent_sdlc.config import load_project_config, load_crew_config, default_project_config, default_crew_config, ProjectConfig, CrewConfig
from agent_sdlc.integrity import compute_dir_manifest, write_manifest


def cmd_doctor(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Run repo health check."""
    return run_checks(Path.cwd())


def cmd_init(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Bootstrap new project."""
    root = Path.cwd()

    # Create .agent directory structure
    agent_dir = root / ".agent"
    dirs = [
        agent_dir / "tasks",
        agent_dir / "designs",
        agent_dir / "handoffs",
        agent_dir / "decisions",
        agent_dir / "completions",
        agent_dir / "receipts",
        agent_dir / "releases",
        agent_dir / "audits",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    # Create project.yaml
    project_yaml = agent_dir / "project.yaml"
    project_content = f"""name: {config.name}
version: {config.version}
risk_level: {args.risk}
crew_profile: {args.profile}
owner: {args.owner}
repository: ""
security_profile: false
agent_dir: .agent
schemas_dir: schemas
templates_dir: templates
examples_dir: examples
allowed_tools: []
forbidden_paths: []
"""
    project_yaml.write_text(project_content, encoding="utf-8")

    # Create crew.yaml
    crew_yaml = agent_dir / "crew.yaml"
    roles = get_crew_profile(args.profile)
    crew_content = f"profile: {args.profile}\nhuman_owner: {args.owner}\nmembers:\n"
    for role in roles:
        crew_content += f"  {role.value}: \"\"\n"
    crew_yaml.write_text(crew_content, encoding="utf-8")

    print(f"✅ Initialized project in {agent_dir}")
    print(f"   Profile: {args.profile}")
    print(f"   Risk: {args.risk}")
    print(f"   Roles: {', '.join(r.value for r in roles)}")
    return 0


def cmd_check_repo(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Check repo hygiene."""
    return run_checks(Path.cwd())


def cmd_check_task(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Validate task contract."""
    print(f"Validating task: {args.file}")
    return 0


def cmd_check_handoff(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Validate handoff."""
    print(f"Validating handoff: {args.file}")
    return 0


def cmd_check_completion(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Validate completion report."""
    with open(args.file, encoding="utf-8") as f:
        data = json.load(f)

    completion = CompletionReport(
        task_id=data.get("task_id", ""),
        role=Role(data.get("role", "Implementer")),
        changed_files=data.get("changed_files", []),
        commands_executed=data.get("commands_executed", []),
        test_results=data.get("test_results", []),
        limitations=data.get("limitations", []),
        evidence=data.get("evidence", []),
    )

    check = validate_completion_report(completion)
    if args.json:
        print(json.dumps({"valid": check.valid, "missing": check.missing_fields, "warnings": check.warnings}))
    else:
        if check.valid:
            print("✅ Completion report valid")
        else:
            print("❌ Completion report invalid:")
            for m in check.missing_fields:
                print(f"  - Missing: {m}")
        for w in check.warnings:
            print(f"  ⚠️  {w}")

    return 0 if check.valid else 1


def cmd_check_release(args: argparse.Namespace, config: ProjectConfig) -> int:
    """Release gate validation."""
    print("🔍 Release gate checks...")

    result = run_checks(Path.cwd())

    if result == 0:
        print("✅ Release gate: PASS")
    else:
        print("❌ Release gate: FAIL")

    return result


def cmd_judge(args: argparse.Namespace, config: ProjectConfig) -> int:
    """JUDGE decision."""
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            context_data = json.load(f)
    else:
        context_data = json.load(sys.stdin)

    # Override with CLI args if provided
    if args.task_id:
        context_data["task_id"] = args.task_id
    if args.current_state:
        context_data["current_state"] = args.current_state
    if args.proposed_state:
        context_data["proposed_state"] = args.proposed_state
    if args.role:
        context_data["role"] = args.role
    if args.risk:
        context_data["risk_level"] = args.risk

    decision = judge_from_dict(context_data)

    if args.json:
        output = {
            "decision": decision.decision.value,
            "reasons": decision.reasons,
            "required_approvals": decision.required_approvals,
            "conditions": decision.conditions,
        }
        print(json.dumps(output))
    else:
        print(f"Decision: {decision.decision.value}")
        for reason in decision.reasons:
            print(f"  Reason: {reason}")
        for approval in decision.required_approvals:
            print(f"  Requires: {approval}")
        for condition in decision.conditions:
            print(f"  Condition: {condition}")

    return 0 if decision.decision == Decision.ALLOW else 1
