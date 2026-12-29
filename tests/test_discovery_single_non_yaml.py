from pathlib import Path

from workflow_sentinel.scanner import discover_workflows


def test_single_non_yaml_target_is_not_treated_as_workflow(tmp_path: Path):
    target = tmp_path / "notes.txt"
    target.write_text("jobs: {}", encoding="utf-8")
    assert discover_workflows(target) == []
