from pathlib import Path
import pytest

from workflow_sentinel.config import load_config


@pytest.mark.parametrize("source", [
    "rules: {}\nrules: {}\n",
    "rules:\n  WS003:\n    enabled: true\n    enabled: false\n",
    "ignore_paths: []\nignore_paths: [legacy/**]\n",
])
def test_duplicate_config_keys_are_rejected(tmp_path: Path, source: str):
    path = tmp_path / "config.yml"
    path.write_text(source, encoding="utf-8")
    with pytest.raises(ValueError, match="Cannot read config"):
        load_config(path)
