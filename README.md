<div align="center">

# Awesome Agent SDLC

**AI-Agent-Assisted Software Development Lifecycle — Standard Documentation Repository**

<img src="social-card.png" alt="Awesome Agent SDLC — AI Agent Software Development Lifecycle Standard" width="100%" />

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Validate](https://github.com/ali-ulu/awesome-agent/actions/workflows/validate.yml/badge.svg)](https://github.com/ali-ulu/awesome-agent/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.2-blue)](https://github.com/ali-ulu/awesome-agent)
[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome)
[![Last Commit](https://img.shields.io/github/last-commit/ali-ulu/awesome-agent/main)](https://github.com/ali-ulu/awesome-agent/commits/main)
[![Stars](https://img.shields.io/github/stars/ali-ulu/awesome-agent?style=social)](https://github.com/ali-ulu/awesome-agent/stargazers)

**Protocols:** [A2A Handoff](A2A_HANDOFF_PROTOCOL.md) · [JUDGE](JUDGE_PROTOCOL.md) · [Workforce Standard](AGENT_WORKFORCE_STANDARD.md) · [Maturity Model](MATURITY_MODEL.md)

</div>

---

## About

**Awesome Agent SDLC** is an open-source standard documentation repository for building software with AI agents in a safe, deterministic, and auditable way. It defines AI agent roles, handoff protocols, validation layers, risk management, and a maturity model; it integrates directly with Cursor, Gemini, Claude, and GitHub Copilot. It is mapped to international standards such as [ISO/IEC 12207, ISO/IEC 42001](docs/ISO_AND_FRAMEWORK_MAPPING.md).

| Feature | Description |
| --- | --- |
| **A2A Handoff Protocol** | Agents hand off work to each other via a structured envelope and a state machine |
| **JUDGE Protocol** | Verification middleware for high-risk work |
| **Agent Workforce Standard** | Roles, permissions, and separation-of-duty |
| **Maturity Model** | A maturity level model spanning Level 0 (Prompt Chaos) → Level 5 |
| **Multi-AI-Tool Support** | Configurations for Cursor (.mdc), Gemini, Claude, GitHub Copilot |
| **CI/CD Integration** | Automated validation via `.github/workflows/validate.yml` |
| **Risk Management** | [Risk Register](docs/RISK_REGISTER.md) and [Go/No-Go](checklists/go-no-go-release.md) checks |
| **Template & Prompt Library** | Ready-made prompts and crew templates for agent teams |

## Repository Map

```
awesome-agent/
├── README.md                  # This file — setup and usage
├── STANDARD.md                # Agent SDLC Standard (lifecycle rules)
├── AGENTS.md                  # Canonical agent instruction file
├── AGENT_WORKFORCE_STANDARD.md# Roles, permissions, separation of duties
├── A2A_HANDOFF_PROTOCOL.md    # Secure agent-to-agent handoff protocol
├── JUDGE_PROTOCOL.md          # Verification middleware
├── MATURITY_MODEL.md          # Maturity level model (Level 0–5)
├── GOVERNANCE.md              # Governance rules
├── SECURITY.md                # Security policy
├── CONFORMANCE.md             # Conformance requirements
├── docs/                      # In-depth technical documentation
│   ├── AALTP_SPECIFICATION.md # Technical profile of the A2A handoff protocol
│   ├── TRUTH_AND_COMPLETION_GUARD.md  # False-completion prevention layer
│   ├── IMPLEMENTATION_GUIDE.md# Step-by-step implementation guide
│   ├── EVALUATION_GUIDE.md    # Deterministic and quantitative evaluations
│   ├── ISO_AND_FRAMEWORK_MAPPING.md   # ISO 12207 / 42001 / 38507 mapping
│   ├── RISK_REGISTER.md       # Agent risk register
│   ├── AGENTOPS_MASTER_PLAN.md# Operational model
│   ├── AGENT_CONFIG_ADAPTERS.md# Multi-AI-tool adaptation layer
│   ├── PROJECT_MANAGEMENT_TEMPLATE.md# Project management template
│   ├── GLOSSARY.md            # Glossary of terms
│   └── product-positioning.md # Product positioning
├── templates/                 # Ready-made templates and prompts
│   ├── prompts/               # 10+ agent prompt templates (Planner → Security)
│   ├── crew.yaml              # Example agent crew definition
│   └── *.md / *.json          # Cursor, Gemini, Claude templates
├── checklists/                # 12+ production and quality checklists
├── anti-patterns/             # 10+ known anti-patterns and how to avoid them
├── engine/                    # Protocol validation engine (Python)
├── schemas/                   # JSON Schema definitions (handoff, judge, completion …)
├── scripts/                   # validate_repo, validate_handoff, validate_completion
├── examples/                  # Sample handoff / completion / judge JSON files
├── tests/                     # Protocol engine tests
├── .cursor/ .gemini/ .github/ # AI tool configurations and CI/CD
└── CHANGELOG.md / LICENSE / CODE_OF_CONDUCT.md / CONTRIBUTING.md
```

## Setup

Clone the repository into your project's root directory, or copy the relevant files:

```bash
git clone https://github.com/ali-ulu/awesome-agent.git
cd awesome-agent
```

Activate the configuration file for the AI tool you use:

| Tool | File |
| --- | --- |
| Cursor | `.cursor/rules/awesome-agent-sdlc.mdc` |
| Gemini CLI | `.gemini/settings.json` + `GEMINI.md` |
| Claude | `CLAUDE.md` |
| GitHub Copilot | `.github/copilot-instructions.md` |

To run the validation steps:

```bash
make validate   # Runs repo, handoff, and completion validations
make test       # Runs the test suite
```

When defining a task chain under the A2A handoff protocol, make sure every handoff is carried inside an **AALTP_Task** envelope:

```text
[DRAFT] → [PROPOSED] → [DESIGNED] → [EXECUTED] → [VERIFIED] → [STAGED] → [DEPLOYED]
   REQ/Planner   Architect      Developer      Test/Validation      JUDGE        Release/Ops
```

No high-risk work can move to the next stage without JUDGE approval.

### Using Templates and Checklists

Ready-made resources for configuring your agent team and enforcing quality gates:

```bash
# Browse the prompt templates: 10+ ready-made agent prompts
cat templates/prompts/ARCHITECT_AGENT_PROMPT.md

# Copy the crew definitions and edit them for your project
cp templates/crew.yaml ./crew.yaml

# Apply the pre-production checklist
cat checklists/agent-production-readiness.md

# Run the validation scripts directly
python3 scripts/validate_repo.py
python3 scripts/validate_handoff.py examples/a2a-handoff-example.json
```

## Maturity Model

| Level | Name | Control Level |
| --- | --- | --- |
| Level 0 | Prompt Chaos | No controls, very high risk |
| Level 1 | Assisted Development | Human approval and manual testing |
| Level 2 | Reviewed Agent | Standard handoff, reviewed |
| Level 3 | Governed Agent | Policy-driven, measurable |
| Level 4 | Autonomous Agent | High automation, full audit |
| Level 5 | Optimized Agent Workforce | Self-improving system |

## Contributing

Contributions are welcome. Please review `CONTRIBUTING.md`. Use the issue templates to report a problem or share an example (pattern/anti-pattern).

## License

This project is licensed under the **GNU Affero General Public License v3.0** (AGPL-3.0). See [LICENSE](LICENSE) for the full text.

## Links

- **Repository:** [github.com/ali-ulu/awesome-agent](https://github.com/ali-ulu/awesome-agent)
- **Author:** [Ali Ulu](https://ai-ulu.com)
- **CHANGELOG:** [Version history](CHANGELOG.md)
- **Governance:** [GOVERNANCE.md](GOVERNANCE.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
