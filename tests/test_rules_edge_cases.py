from workflow_sentinel.rules import analyze_workflow


def test_quoted_false_disables_checkout_credentials_warning():
    workflow = {"jobs": {"build": {"steps": [{
        "uses": "actions/checkout@v4", "with": {"persist-credentials": "false"}
    }]}}}
    assert "WS005" not in {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}


def test_job_scoped_write_permission_is_reported():
    workflow = {"jobs": {"build": {"permissions": {"contents": "write"}, "steps": []}}}
    assert any(item.rule_id == "WS002" and item.location == "jobs.build.permissions"
               for item in analyze_workflow(workflow, "ci.yml"))


def test_pr_target_flags_expression_based_untrusted_checkout_ref():
    workflow = {"on": {"pull_request_target": {}}, "permissions": {"contents": "write"},
        "jobs": {"build": {"steps": [{"uses": "actions/checkout@v4",
        "with": {"ref": "${{ github.event.pull_request.head.sha }}"}}]}}}
    assert "WS006" in {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}
