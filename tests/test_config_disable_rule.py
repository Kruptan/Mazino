from pathlib import Path

from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_disabled_rule_is_removed_from_findings(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS003:\n    enabled: false\n", encoding="utf-8")
    finding = Finding("WS003", "warning", "mutable ref", "ci.yml", "jobs.build.uses")
    assert apply_config([finding], load_config(path)) == []
