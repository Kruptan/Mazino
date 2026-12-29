from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_config_rejects_unknown_severity(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS003:\n    severity: urgent\n", encoding="utf-8")
    with pytest.raises(ValueError, match="severity must be one of"):
        load_config(path)
