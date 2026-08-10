# Awesome Agent SDLC Protocol

**The ISO 9001 for AI Agent Development** — Comprehensive standards, protocols, and tools for production-ready AI agent software development lifecycle.

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Validation](https://github.com/awesome-agent-sdlc/awesome-agent-sdlc/actions/workflows/validate.yml/badge.svg)](https://github.com/awesome-agent-sdlc/awesome-agent-sdlc/actions)
[![Version](https://img.shields.io/badge/version-1.0-green.svg)](CHANGELOG.md)

## 🎯 Overview

Awesome Agent SDLC provides a complete framework for standardizing AI agent-assisted software development. It includes:

- **5 Core Standards**: Workforce, Handoff, Judge, Maturity, Conformance
- **Working Protocol Engine**: Python implementation with validation guards
- **AI Agent Configuration**: Ready-to-use configs for Claude, Codex, Gemini, Copilot, Cursor
- **18+ Patterns & Anti-Patterns**: Battle-tested design patterns
- **16 Checklists**: Practical verification tools
- **14+ Templates**: Production-ready templates
- **Zero Dependencies**: Pure Python, works everywhere

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/awesome-agent-sdlc/awesome-agent-sdlc.git
cd awesome-agent-sdlc

# 2. Validate your setup
python3 scripts/validate_repo.py

# 3. Run tests
PYTHONPATH=/workspace python3 tests/test_protocol_engine.py
PYTHONPATH=/workspace python3 tests/test_truth_and_completion_guards.py

# 4. Validate a handoff example
python3 scripts/validate_handoff.py examples/a2a-handoff-example.json

# 5. Validate a completion report
python3 scripts/validate_completion.py examples/completion-report-example.json
```

## 📋 Requirements

- **Python**: 3.9 or higher
- **Dependencies**: None (zero external dependencies!)
- **Platform**: Linux, macOS, Windows

## 📦 Package Contents

| Category | Files | Description |
|----------|-------|-------------|
| **Core Standards** | 5 files | Workforce, A2A Handoff, JUDGE, Maturity, Conformance |
| **Documentation** | 10+ files | README, AGENTS, Governance, Security, Contributing |
| **AI Configs** | 8+ files | Claude Code, Codex, Gemini, Copilot, Cursor rules |
| **Engine** | 7 Python modules | Protocol engine, guards, validators |
| **Scripts** | 3 validators | Repo, handoff, completion validation |
| **Tests** | 2 test suites | Unit tests for engine and guards |
| **Schemas** | 9 JSON schemas | Handoff, completion, evidence schemas |
| **Patterns** | 8 patterns | Design patterns for agent workflows |
| **Anti-Patterns** | 10 anti-patterns | Common mistakes to avoid |
| **Checklists** | 16 checklists | Verification checklists |
| **Templates** | 14+ templates | Ready-to-use templates |
| **Examples** | 3+ examples | Sample handoffs and reports |

## 🔬 Core Protocols

### A2A Handoff Protocol
Agent-to-Agent handoff protocol ensuring safe, deterministic, and auditable task transitions.

```json
{
  "task_id": "TASK-123",
  "previous_agent": {"agent_type": "ARCHITECT", "signature": "hmac-sha256:..."},
  "target_agent": {"agent_type": "DEVELOPER"},
  "state": {"from": "DESIGNED", "to": "EXECUTED"},
  "risk_level": "medium"
}
```

**Key Rules:**
- High-risk tasks require human intervention before staging/deployment
- All transitions must be cryptographically signed
- Token budgets and retry limits are enforced
- Invalid transitions are rejected with detailed error messages

### JUDGE Protocol
Verification middleware for high-risk operations providing evidence-backed validation.

**Decision Types:**
- `ALLOW`: Transition is valid and safe
- `DENY`: Validation failed, requires rework
- `ESCALATE`: High-risk operation needs human approval

### Agent Workforce Standard
Role-based agent system with separation of duties and least-privilege access.

**Roles:** DRAFT → REQUIREMENTS → ARCHITECT → DEVELOPER → TESTER → JUDGE → OPS → DEPLOYED

## 🎓 Maturity Levels

| Level | Name | Description | Validation |
|-------|------|-------------|------------|
| **0** | Ad-Hoc | No structure | Self-assessment |
| **1** | Structured | Basic docs present | `validate_repo.py --level 1` |
| **2** | Managed | Handoff protocol implemented | `validate_handoff.py` |
| **3** | Defined | Full protocol suite | All validations pass |
| **4** | Quantitatively Managed | Metrics & analytics | Custom metrics required |
| **5** | Optimizing | Continuous improvement | Audit trail + automation |

**Self-Assessment Score:** Take the 15-question quiz in [MATURITY_MODEL.md](MATURITY_MODEL.md)

## 🏅 Conformance Certification

Achieve certified compliance with automated validation:

```bash
# Level 1 Certification
python3 scripts/validate_repo.py --level 1

# Level 2 Certification  
python3 scripts/validate_repo.py --level 2 && \
python3 scripts/validate_handoff.py examples/handoff.json

# Level 3+ Certification
make validate-level-3
```

**Badges:**
```markdown
![Level 2 Certified](https://img.shields.io/badge/Agent%20SDLC-Level%202-blue)
![Level 3 Certified](https://img.shields.io/badge/Agent%20SDLC-Level%203-green)
![Level 4 Certified](https://img.shields.io/badge/Agent%20SDLC-Level%204-orange)
![Level 5 Certified](https://img.shields.io/badge/Agent%20SDLC-Level%205-red)
```

## 💻 Usage

### For Developers
1. Copy relevant config files to your project
2. Integrate validation scripts into CI/CD
3. Use patterns and checklists for best practices
4. Track maturity level progression

### For AI Agents
1. Read agent-specific configuration (`.claude/`, `.codex/`, etc.)
2. Follow role-based permissions in Workforce Standard
3. Use A2A Handoff Protocol for task transitions
4. Apply JUDGE Protocol for high-risk operations

### Validation Commands
```bash
# Repository validation
python3 scripts/validate_repo.py

# Handoff validation
python3 scripts/validate_handoff.py <handoff.json>

# Completion validation
python3 scripts/validate_completion.py <completion.json>

# All validations
make validate
```

## 🏗️ Project Structure

```
awesome-agent-sdlc/
├── standards/           # Core standards (Workforce, A2A, JUDGE)
├── engine/              # Protocol engine implementation
│   ├── protocol_engine.py
│   └── guards/          # Validation guards
├── scripts/             # Validation tools
├── tests/               # Test suites
├── examples/            # JSON examples
├── schemas/             # JSON Schema definitions
├── patterns/            # Design patterns
├── anti-patterns/       # Anti-patterns
├── checklists/          # Verification checklists
├── templates/           # Templates
├── docs/                # Additional documentation
├── .claude/             # Claude Code configuration
├── .codex/              # GitHub Copilot/Codex configuration
├── .cursor/             # Cursor rules
├── .gemini/             # Gemini settings
└── .github/             # GitHub configurations
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the **GNU Affero General Public License v3.0** (AGPL-3.0).

**Key Points:**
- ✅ Free to use, modify, and distribute
- ✅ Must disclose source code for network services
- ✅ Commercial use allowed (contact us for enterprise licensing)
- ✅ Patent rights included

See [LICENSE](LICENSE) for the full license text.

**Commercial Licensing:** Enterprise licenses without AGPL requirements are available. Contact us for details.

## 🔒 Security

See [SECURITY.md](SECURITY.md) for our security policy and vulnerability reporting process.

## 📞 Support

- **Documentation**: See individual markdown files
- **Issues**: [GitHub Issues](https://github.com/awesome-agent-sdlc/awesome-agent-sdlc/issues)
- **Discussions**: [GitHub Discussions](https://github.com/awesome-agent-sdlc/awesome-agent-sdlc/discussions)
- **Email**: support@awesome-agent-sdlc.org (coming soon)

## 🌟 Community

- **Discord Server**: Coming soon
- **Twitter**: @AwesomeAgentSDLC (coming soon)
- **LinkedIn**: Awesome Agent SDLC (coming soon)

## 📈 Roadmap

See [TODO.md](TODO.md) for our comprehensive roadmap with 100+ planned features across 14 phases.

**Next Milestones:**
- [ ] PyPI package release
- [ ] MkDocs documentation website
- [ ] VS Code extension
- [ ] Certification program launch
- [ ] Enterprise partnerships

## 🙏 Acknowledgments

Inspired by:
- ISO 9001 Quality Management
- NIST AI Risk Management Framework
- IEEE Standards for AI Systems
- Open Source Initiative guidelines

---

**Built with ❤️ for the AI Agent Community**

*Copyright (C) 2026 Awesome Agent SDLC contributors*
