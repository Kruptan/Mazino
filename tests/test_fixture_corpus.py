from pathlib import Path

from workflow_sentinel.scanner import scan_file

FIXTURES = Path(__file__).parent / "fixtures" / "workflows"


def test_insecure_real_world_fixture_reports_expected_rules():
    findings = scan_file(FIXTURES / "insecure-ci.yml")
    rule_ids = {finding.rule_id for finding in findings}
    assert {"WS002", "WS003", "WS004", "WS005", "WS006"} <= rule_ids


def test_secure_real_world_fixture_has_no_findings():
    findings = scan_file(FIXTURES / "secure-ci.yml")
    assert findings == []
