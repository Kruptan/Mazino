from pathlib import Path
import pytest
from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_config_can_disable_override_and_ignore_paths(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS003:\n    enabled: false\n  WS004:\n    severity: critical\nignore_paths:\n  - \"**/legacy/**\"\n", encoding="utf-8")
    config = load_config(path)
    findings = [
        Finding("WS003", "warning", "mutable", "ci.yml", "jobs.a.uses"),
        Finding("WS004", "high", "unsafe", "ci.yml", "jobs.a.run"),
        Finding("WS001", "warning", "missing", "legacy/ci.yml", "permissions"),
    ]
    result = apply_config(findings, config)
    assert [(item.rule_id, item.severity) for item in result] == [("WS004", "critical")]


def test_config_rejects_unknown_rule_options(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS999:\n    enabled: true\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid configuration"):
        load_config(path)
