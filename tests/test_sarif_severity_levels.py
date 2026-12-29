from workflow_sentinel.cli import to_sarif
from workflow_sentinel.rules import Finding


def test_sarif_levels_follow_project_severity():
    findings = [
        Finding("WS001", "info", "info", "ci.yml", "a"),
        Finding("WS002", "warning", "warning", "ci.yml", "b"),
        Finding("WS003", "high", "high", "ci.yml", "c"),
        Finding("WS004", "critical", "critical", "ci.yml", "d"),
    ]
    report = to_sarif(findings)
    results = report["runs"][0]["results"]
    assert [item["level"] for item in results] == ["note", "warning", "error", "error"]
    rules = report["runs"][0]["tool"]["driver"]["rules"]
    assert [item["defaultConfiguration"]["level"] for item in rules] == ["note", "warning", "error", "error"]
