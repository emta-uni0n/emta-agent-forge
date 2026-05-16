"""Agent blueprint models and rendering."""
from __future__ import annotations
from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any

class AgentForgeError(ValueError):
    """Raised when an agent blueprint is invalid."""

@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ToolSpec":
        return cls(str(data["name"]), str(data.get("description", "")))

@dataclass(frozen=True)
class AgentBlueprint:
    name: str
    purpose: str
    instructions: tuple[str, ...]
    tools: tuple[ToolSpec, ...] = field(default_factory=tuple)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AgentBlueprint":
        blueprint = cls(str(data["name"]), str(data["purpose"]), tuple(data.get("instructions", [])), tuple(ToolSpec.from_dict(tool) for tool in data.get("tools", [])))
        validate_blueprint(blueprint)
        return blueprint

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "purpose": self.purpose, "instructions": list(self.instructions), "tools": [tool.__dict__ for tool in self.tools]}

def validate_blueprint(blueprint: AgentBlueprint) -> None:
    if not blueprint.name.strip():
        raise AgentForgeError("agent name is required")
    if not blueprint.purpose.strip():
        raise AgentForgeError("agent purpose is required")
    if not blueprint.instructions:
        raise AgentForgeError("at least one instruction is required")
    names = [tool.name for tool in blueprint.tools]
    if len(names) != len(set(names)):
        raise AgentForgeError("tool names must be unique")

def render_blueprint(blueprint: AgentBlueprint) -> str:
    validate_blueprint(blueprint)
    lines = [f"# {blueprint.name}", "", f"Purpose: {blueprint.purpose}", "", "## Instructions"]
    lines += [f"- {item}" for item in blueprint.instructions]
    if blueprint.tools:
        lines += ["", "## Tools"] + [f"- `{tool.name}`: {tool.description}" for tool in blueprint.tools]
    return "\n".join(lines) + "\n"

def load_blueprint(path: str | Path) -> AgentBlueprint:
    with Path(path).open("r", encoding="utf-8") as handle:
        return AgentBlueprint.from_dict(json.load(handle))
