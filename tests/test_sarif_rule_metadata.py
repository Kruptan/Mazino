from workflow_sentinel.cli import to_sarif
from workflow_sentinel.rules import analyze_workflow

def test_sarif_rules_include_help_metadata():
    findings = analyze_workflow({"permissions": "write-all", "jobs": {}}, "ci.yml")
    rule = to_sarif(findings)["runs"][0]["tool"]["driver"]["rules"][0]
    assert rule["id"] == "WS002"
    assert rule["shortDescription"]["text"]
    assert rule["fullDescription"]["text"]
    assert rule["helpUri"].startswith("https://")
