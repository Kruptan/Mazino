from workflow_sentinel.config import apply_config
from workflow_sentinel.rules import Finding


def test_ignore_globs_normalize_windows_separators():
    finding = Finding("WS001", "warning", "missing permissions", r"workflows\\legacy\\ci.yml", "permissions")
    config = {"rules": {}, "ignore_paths": ["workflows/legacy/**"]}
    assert apply_config([finding], config) == []


def test_ignore_globs_still_match_posix_paths():
    finding = Finding("WS001", "warning", "missing permissions", "workflows/legacy/ci.yml", "permissions")
    config = {"rules": {}, "ignore_paths": ["workflows/legacy/**"]}
    assert apply_config([finding], config) == []
