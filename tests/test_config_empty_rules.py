from pathlib import Path

from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_empty_rule_options_preserve_finding(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules: {}\n", encoding="utf-8")
    finding = Finding("WS001", "warning", "missing permissions", "ci.yml", "permissions")
    assert apply_config([finding], load_config(path)) == [finding]
