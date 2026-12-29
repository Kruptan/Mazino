from workflow_sentinel.rules import analyze_workflow


def test_mixed_case_write_permission_is_detected():
    workflow = {"permissions": {"contents": "ReAd", "issues": "WrItE"}, "jobs": {}}
    findings = analyze_workflow(workflow, "ci.yml")
    assert any(item.rule_id == "WS002" for item in findings)
