# emta-agent-forge

`emta-agent-forge` is a blueprint generator for small AI agents, workflow roles, and tool-enabled automations. It keeps agent purpose and instructions explicit before implementation starts.

## Features

- Create starter agent blueprints
- Validate purpose, instructions, and tool names
- Render blueprints as readable markdown
- Use a minimal JSON format that is easy to review

## Install

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
agentforge new agent.json --name review-agent --purpose "Review pull requests"
agentforge render examples/review-agent.json
```

## Development

```bash
python -m pytest
python -m ruff check .
```

## License

MIT
