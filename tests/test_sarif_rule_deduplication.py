from workflow_sentinel.cli import to_sarif
from workflow_sentinel.rules import Finding


def test_sarif_defines_each_rule_once_for_multiple_findings():
    findings = [
        Finding("WS003", "warning", "first", "one.yml", "jobs.a.steps[0].uses"),
        Finding("WS003", "warning", "second", "two.yml", "jobs.b.steps[0].uses"),
    ]

    run = to_sarif(findings)["runs"][0]
    assert [rule["id"] for rule in run["tool"]["driver"]["rules"]] == ["WS003"]
    assert [result["ruleId"] for result in run["results"]] == ["WS003", "WS003"]
