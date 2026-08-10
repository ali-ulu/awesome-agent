#!/usr/bin/env python3
from pathlib import Path
import json
import sys

REQUIRED_FILES = [
    "README.md",
    "STANDARD.md",
    "AGENT_WORKFORCE_STANDARD.md",
    "A2A_HANDOFF_PROTOCOL.md",
    "JUDGE_PROTOCOL.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".gemini/settings.json",
    ".github/copilot-instructions.md",
    ".cursor/rules/awesome-agent-sdlc.mdc",
    "docs/AGENT_CONFIG_ADAPTERS.md",
    "checklists/agent-config-readiness.md",
    "templates/AGENTS_MD_TEMPLATE.md",
    "templates/CLAUDE_MD_TEMPLATE.md",
    "templates/GEMINI_MD_TEMPLATE.md",
    "templates/GEMINI_SETTINGS_TEMPLATE.json",
    "templates/COPILOT_INSTRUCTIONS_TEMPLATE.md",
    "templates/CURSOR_RULE_TEMPLATE.mdc",
    "schemas/handoff.schema.json",
    "schemas/judge-decision.schema.json",
    "templates/AGENT_TASK_TEMPLATE.md",
    "checklists/agent-production-readiness.md",
    "docs/TRUTH_AND_COMPLETION_GUARD.md",
    "engine/guards/completion_gate.py",
    "schemas/completion-report.schema.json",
    "checklists/truth-and-completion-checklist.md",
    "patterns/canonical-agent-instructions.md",
    "anti-patterns/duplicated-agent-instructions.md",
]

root = Path(__file__).resolve().parents[1]
missing = [p for p in REQUIRED_FILES if not (root / p).exists()]
if missing:
    print("Missing required files:")
    for p in missing:
        print(f"- {p}")
    sys.exit(1)

for schema in (root / "schemas").glob("*.json"):
    json.loads(schema.read_text(encoding="utf-8"))

print("Repository contract validation passed.")
