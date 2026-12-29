from workflow_sentinel.baseline import fingerprint
from workflow_sentinel.rules import Finding


def test_baseline_fingerprint_normalizes_windows_and_posix_separators():
    posix = Finding("WS003", "warning", "mutable", "workflows/ci.yml", "jobs.build.uses")
    windows = Finding("WS003", "warning", "mutable", "workflows\\ci.yml", "jobs.build.uses")

    assert fingerprint(posix) == fingerprint(windows)


def test_baseline_fingerprint_removes_redundant_current_directory_prefix():
    relative = Finding("WS003", "warning", "mutable", "workflows/ci.yml", "jobs.build.uses")
    dotted = Finding("WS003", "warning", "mutable", "./workflows/ci.yml", "jobs.build.uses")

    assert fingerprint(relative) == fingerprint(dotted)
