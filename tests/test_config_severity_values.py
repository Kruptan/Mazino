from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


@pytest.mark.parametrize("severity", ["info", "warning", "high", "critical"])
def test_config_accepts_every_supported_severity(tmp_path: Path, severity: str):
    config_path = tmp_path / "config.yml"
    config_path.write_text(f"rules:\\n  WS004:\\n    severity: {severity}\\n", encoding="utf-8")

    assert load_config(config_path)["rules"]["WS004"]["severity"] == severity
