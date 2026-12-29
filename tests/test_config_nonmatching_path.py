from pathlib import Path

from workflow_sentinel.config import apply_config, load_config
from workflow_sentinel.rules import Finding


def test_nonmatching_path_is_not_filtered(tmp_path: Path):
    path = tmp_path / "config.yml"
    path.write_text("ignore_paths:\n  - '**/generated/**'\n", encoding="utf-8")
    finding = Finding("WS001", "warning", "missing permissions", "workflows/ci.yml", "permissions")
    assert apply_config([finding], load_config(path)) == [finding]
