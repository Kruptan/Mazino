from pathlib import Path

from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_rule_severity_override_changes_only_result(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS004:\n    severity: critical\n", encoding="utf-8")
    finding = Finding("WS004", "high", "unsafe expression", "ci.yml", "jobs.build.run")
    result = apply_config([finding], load_config(path))
    assert result[0].severity == "critical"
    assert finding.severity == "high"
