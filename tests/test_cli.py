from agentforge.cli import main

def test_cli_new_and_render(tmp_path, capsys):
    path = tmp_path / "agent.json"
    assert main(["new", str(path), "--name", "helper", "--purpose", "Help users"]) == 0
    assert main(["render", str(path)]) == 0
    out = capsys.readouterr().out
    assert "created" in out
    assert "# helper" in out
