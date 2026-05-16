import pytest
from agentforge.blueprint import AgentBlueprint, AgentForgeError, ToolSpec, render_blueprint, validate_blueprint

def test_render_blueprint_includes_tools():
    blueprint = AgentBlueprint("helper", "Help", ("Be clear.",), (ToolSpec("search", "Find files."),))
    rendered = render_blueprint(blueprint)
    assert "# helper" in rendered
    assert "`search`" in rendered

def test_validate_rejects_duplicate_tools():
    blueprint = AgentBlueprint("helper", "Help", ("Be clear.",), (ToolSpec("x", "one"), ToolSpec("x", "two")))
    with pytest.raises(AgentForgeError):
        validate_blueprint(blueprint)
