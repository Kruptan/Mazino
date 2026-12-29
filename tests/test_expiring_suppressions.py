from pathlib import Path

from workflow_sentinel.scanner import scan_file


def _scan(tmp_path: Path, source: str):
    path = tmp_path / "workflow.yml"
    path.write_text(source, encoding="utf-8")
    return scan_file(path)


def test_valid_suppression_hides_only_the_matching_finding(tmp_path: Path):
    findings = _scan(
        tmp_path,
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary migration" expires=2099-12-31\njobs: {}\n',
    )
    assert "WS002" not in {item.rule_id for item in findings}


def test_expired_suppression_keeps_finding_and_reports_diagnostic(tmp_path: Path):
    findings = _scan(
        tmp_path,
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary migration" expires=2000-01-01\njobs: {}\n',
    )
    ids = {item.rule_id for item in findings}
    assert {"WS002", "WS008"} <= ids


def test_malformed_suppression_is_reported_without_hiding_finding(tmp_path: Path):
    findings = _scan(
        tmp_path,
        '# workflow-sentinel: ignore WS002\npermissions: write-all\njobs: {}\n',
    )
    ids = {item.rule_id for item in findings}
    assert {"WS002", "WS008"} <= ids


def test_unused_or_mismatched_suppression_is_reported(tmp_path: Path):
    findings = _scan(
        tmp_path,
        'permissions: write-all # workflow-sentinel: ignore WS003 reason="not applicable" expires=2099-12-31\njobs: {}\n',
    )
    ids = {item.rule_id for item in findings}
    assert {"WS002", "WS008"} <= ids


def test_invalid_calendar_date_is_reported(tmp_path: Path):
    findings = _scan(
        tmp_path,
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary" expires=2099-02-30\njobs: {}\n',
    )
    ids = {item.rule_id for item in findings}
    assert {"WS002", "WS008"} <= ids
