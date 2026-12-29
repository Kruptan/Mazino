from workflow_sentinel.scanner import discover_workflows

def test_discovery_skips_common_dependency_and_hidden_directories(tmp_path):
    for folder in (".git", ".venv", "node_modules", "vendor"):
        path = tmp_path / folder
        path.mkdir()
        (path / "workflow.yml").write_text("jobs: {}", encoding="utf-8")
    visible = tmp_path / "workflows"
    visible.mkdir()
    expected = visible / "ci.yml"
    expected.write_text("jobs: {}", encoding="utf-8")
    assert discover_workflows(tmp_path) == [expected]
