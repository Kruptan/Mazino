from workflow_sentinel.rules import analyze_workflow


def test_string_false_disables_checkout_credential_warning():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"test": {"steps": [
        {"uses": "actions/checkout@v4", "with": {"persist-credentials": "false"}}
    ]}}}
    assert "WS005" not in {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}
