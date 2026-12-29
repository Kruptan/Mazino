from pathlib import Path

from workflow_sentinel.config import load_config


def test_empty_config_file_uses_defaults(tmp_path: Path):
    path = tmp_path / "empty.yml"
    path.write_text("", encoding="utf-8")
    assert load_config(path) == {"rules": {}, "ignore_paths": []}
