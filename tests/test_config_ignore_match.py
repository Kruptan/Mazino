from pathlib import Path

from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_ignore_path_pattern_filters_matching_finding(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("ignore_paths:\n  - '**/legacy/**'\n", encoding="utf-8")
    finding = Finding("WS001", "warning", "missing permissions", "legacy/ci.yml", "permissions")
    assert apply_config([finding], load_config(path)) == []
