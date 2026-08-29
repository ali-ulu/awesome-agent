"""Configuration: crew profile, project settings."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

try:
    from agent_sdlc.transitions import Role, RiskLevel, CREW_PROFILES, get_crew_profile
except ImportError:
    from transitions import Role, RiskLevel, CREW_PROFILES, get_crew_profile


@dataclass
class ProjectConfig:
    """Project-level configuration."""
    name: str = "agent-sdlc-project"
    version: str = "0.1.0"
    risk_level: RiskLevel = RiskLevel.LOW
    crew_profile: str = "standard"
    owner: str = ""
    repository: str = ""
    security_profile: bool = False
    
    # Paths
    agent_dir: str = ".agent"
    schemas_dir: str = "schemas"
    templates_dir: str = "templates"
    examples_dir: str = "examples"
    
    # Tool allowances
    allowed_tools: list[str] = field(default_factory=list)
    forbidden_paths: list[str] = field(default_factory=list)
    
    def get_roles(self) -> list[Role]:
        """Get roles for this project's crew profile."""
        return get_crew_profile(self.crew_profile)
    
    def is_security_profile(self) -> bool:
        """Check if security profile is enabled."""
        return self.security_profile


@dataclass
class CrewConfig:
    """Crew/team configuration."""
    profile: str = "standard"
    human_owner: str = ""
    members: dict[str, str] = field(default_factory=dict)  # role -> person/agent
    
    def get_roles(self) -> list[Role]:
        return get_crew_profile(self.profile)


def load_project_config(config_path: Path) -> ProjectConfig:
    """Load project config from YAML file."""
    import yaml
    
    if not config_path.exists():
        return ProjectConfig()
    
    with open(config_path, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    
    # Convert risk_level string to enum
    risk_str = data.get("risk_level", "low").upper()
    risk_level = RiskLevel[risk_str] if risk_str in RiskLevel.__members__ else RiskLevel.LOW
    
    return ProjectConfig(
        name=data.get("name", "agent-sdlc-project"),
        version=data.get("version", "0.1.0"),
        risk_level=risk_level,
        crew_profile=data.get("crew_profile", "standard"),
        owner=data.get("owner", ""),
        repository=data.get("repository", ""),
        security_profile=data.get("security_profile", False),
        agent_dir=data.get("agent_dir", ".agent"),
        schemas_dir=data.get("schemas_dir", "schemas"),
        templates_dir=data.get("templates_dir", "templates"),
        examples_dir=data.get("examples_dir", "examples"),
        allowed_tools=data.get("allowed_tools", []),
        forbidden_paths=data.get("forbidden_paths", []),
    )


def load_crew_config(config_path: Path) -> CrewConfig:
    """Load crew config from YAML file."""
    import yaml
    
    if not config_path.exists():
        return CrewConfig()
    
    with open(config_path, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    
    return CrewConfig(
        profile=data.get("profile", "standard"),
        human_owner=data.get("human_owner", ""),
        members=data.get("members", {}),
    )


def default_project_config() -> ProjectConfig:
    """Create default project config."""
    return ProjectConfig()


def default_crew_config() -> CrewConfig:
    """Create default crew config."""
    return CrewConfig()