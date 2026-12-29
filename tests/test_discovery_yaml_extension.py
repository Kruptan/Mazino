from pathlib import Path

from workflow_sentinel.scanner import discover_workflows


def test_discovery_accepts_yaml_extension_case_insensitively(tmp_path: Path):
    upper = tmp_path / "workflow.YAML"
    lower = tmp_path / "workflow.yml"
    upper.write_text("jobs: {}\n", encoding="utf-8")
    lower.write_text("jobs: {}\n", encoding="utf-8")
    assert discover_workflows(tmp_path) == sorted([upper, lower])
