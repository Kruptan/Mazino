from pathlib import Path

import pytest

from workflow_sentinel.scanner import scan_file


def test_yaml_11_on_trigger_is_recognized(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "on:\n  pull_request_target:\njobs:\n  build:\n"
        "    steps:\n      - uses: actions/checkout@v4\n"
        "        with:\n          ref: refs/pull/12/head\n",
        encoding="utf-8",
    )

    findings = scan_file(path)

    assert "WS006" in {finding.rule_id for finding in findings}


def test_yaml_aliases_are_supported(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "permissions: &read_permissions\n  contents: read\n"
        "jobs:\n  build:\n    permissions: *read_permissions\n"
        "    steps: []\n",
        encoding="utf-8",
    )

    assert scan_file(path) == []


def test_multiple_yaml_documents_are_rejected_with_clear_error(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("jobs: {}\n---\njobs: {}\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Cannot read workflow"):
        scan_file(path)
