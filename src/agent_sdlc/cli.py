"""CLI entry point for agent-sdlc."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from agent_sdlc.commands import (
    cmd_doctor, cmd_init, cmd_check_repo, cmd_check_task,
    cmd_check_handoff, cmd_check_completion, cmd_check_release,
    cmd_judge,
)
from agent_sdlc.config import load_project_config, default_project_config, ProjectConfig


def create_parser() -> argparse.ArgumentParser:
    """Create argument parser."""
    parser = argparse.ArgumentParser(
        prog="agent-sdlc",
        description="Awesome Agent SDLC - Endüstriyel Uygulama Sistemi",
    )
    parser.add_argument("--version", action="version", version="0.1.0")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of human-readable")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # doctor
    subparsers.add_parser("doctor", help="Repo health check (alias for check repo)")

    # init
    init_parser = subparsers.add_parser("init", help="Bootstrap new project")
    init_parser.add_argument("--profile", choices=["lite", "standard", "controlled"], default="standard")
    init_parser.add_argument("--risk", choices=["low", "medium", "high", "critical"], default="low")
    init_parser.add_argument("--owner", default="")

    # check
    check_parser = subparsers.add_parser("check", help="Validation commands")
    check_sub = check_parser.add_subparsers(dest="check_command", required=True)

    check_sub.add_parser("repo", help="Repo hygiene check")

    task_parser = check_sub.add_parser("task", help="Validate task contract")
    task_parser.add_argument("file", help="Task JSON file")

    handoff_parser = check_sub.add_parser("handoff", help="Validate handoff")
    handoff_parser.add_argument("file", help="Handoff JSON file")

    completion_parser = check_sub.add_parser("completion", help="Validate completion report")
    completion_parser.add_argument("file", help="Completion report JSON file")

    release_parser = check_sub.add_parser("release", help="Release gate validation")
    release_parser.add_argument("--skip-tests", action="store_true")

    # judge
    judge_parser = subparsers.add_parser("judge", help="JUDGE decision")
    judge_parser.add_argument("file", nargs="?", help="Context JSON file (or stdin)")
    judge_parser.add_argument("--task-id", default="")
    judge_parser.add_argument("--current-state", default="DRAFT")
    judge_parser.add_argument("--proposed-state", default="PROPOSED")
    judge_parser.add_argument("--role", default="Planner")
    judge_parser.add_argument("--risk", default="low")

    return parser


def main() -> int:
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    # Load config
    config = default_project_config()
    project_yaml = Path.cwd() / ".agent" / "project.yaml"
    if project_yaml.exists():
        config = load_project_config(project_yaml)

    # Dispatch
    commands = {
        "doctor": cmd_doctor,
        "init": cmd_init,
        "check": lambda a, c: {
            "repo": cmd_check_repo,
            "task": cmd_check_task,
            "handoff": cmd_check_handoff,
            "completion": cmd_check_completion,
            "release": cmd_check_release,
        }[a.check_command](a, c),
        "judge": cmd_judge,
    }

    handler = commands.get(args.command)
    if not handler:
        parser.print_help()
        return 1

    try:
        return handler(args, config)
    except Exception as e:
        if args.json:
            print(json.dumps({"error": str(e)}))
        else:
            print(f"❌ Error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
