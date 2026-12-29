from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_config_rejects_string_enabled_flag(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules:\n  WS003:\n    enabled: 'false'\n", encoding="utf-8")
    with pytest.raises(ValueError, match="enabled must be a boolean"):
        load_config(path)
