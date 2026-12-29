from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_config_rejects_list_for_rules(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("rules: []\n", encoding="utf-8")
    with pytest.raises(ValueError, match="rules must be a mapping"):
        load_config(path)
