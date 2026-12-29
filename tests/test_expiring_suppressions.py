from pathlib import Path

from workflow_sentinel.scanner import scan_file


def test_valid_suppression_hides_only_matching_finding(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary migration" expires=2099-12-31\njobs: {}\n',
        encoding="utf-8",
    )
    assert "WS002" not in {item.rule_id for item in scan_file(path)}


def test_expired_suppression_keeps_finding_and_reports_diagnostic(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary migration" expires=2000-01-01\njobs: {}\n',
        encoding="utf-8",
    )
    ids = {item.rule_id for item in scan_file(path)}
    assert {"WS002", "WS008"} <= ids


def test_malformed_suppression_is_reported(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("# workflow-sentinel: ignore WS002\npermissions: write-all\njobs: {}\n", encoding="utf-8")
    assert "WS008" in {item.rule_id for item in scan_file(path)}
