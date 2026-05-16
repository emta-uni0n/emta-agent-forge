"""Command-line interface for agentforge."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .blueprint import AgentBlueprint, AgentForgeError, ToolSpec, load_blueprint, render_blueprint

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agentforge", description="Generate and render small AI agent blueprints.")
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="create a starter blueprint")
    new.add_argument("path", type=Path)
    new.add_argument("--name", required=True)
    new.add_argument("--purpose", required=True)
    render = sub.add_parser("render", help="render a blueprint as markdown")
    render.add_argument("path", type=Path)
    return parser

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "new":
            return _new(args.path, args.name, args.purpose)
        if args.command == "render":
            print(render_blueprint(load_blueprint(args.path)), end="")
            return 0
    except (OSError, json.JSONDecodeError, AgentForgeError) as exc:
        print(f"agentforge: {exc}", file=sys.stderr)
        return 1
    return 2

def _new(path: Path, name: str, purpose: str) -> int:
    blueprint = AgentBlueprint(name, purpose, ("Clarify the user's goal before acting.", "Prefer small reversible changes.", "Report results with concise evidence."), (ToolSpec("shell", "Run local validation commands."),))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(blueprint.to_dict(), indent=2) + "\n", encoding="utf-8")
    print(f"created {path}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
