from pathlib import Path

from workflow_sentinel.scanner import discover_workflows


def test_discovery_ignores_json_and_markdown_files(tmp_path: Path):
    (tmp_path / "workflow.json").write_text("{}", encoding="utf-8")
    (tmp_path / "notes.md").write_text("not a workflow", encoding="utf-8")
    assert discover_workflows(tmp_path) == []
