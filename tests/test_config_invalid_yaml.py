from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_malformed_yaml_has_clear_config_error(tmp_path: Path):
    path = tmp_path / "broken.yml"
    path.write_text("rules: [\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Cannot read config"):
        load_config(path)
