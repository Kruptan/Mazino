from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


def test_config_rejects_sequence_root(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("- rules\n- ignore_paths\n", encoding="utf-8")
    with pytest.raises(ValueError, match="mapping"):
        load_config(path)
