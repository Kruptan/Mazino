from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_config_rejects_scalar_ignore_paths(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("ignore_paths: '**/generated/**'\n", encoding="utf-8")
    with pytest.raises(ValueError, match="must be a list"):
        load_config(path)
