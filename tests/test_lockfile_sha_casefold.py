from workflow_sentinel.rules import analyze_workflow


def test_lockfile_sha_comparison_is_case_insensitive():
    sha = "a" * 40
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": [
        {"uses": "actions/checkout@" + sha.upper()}
    ]}}}
    findings = analyze_workflow(workflow, "ci.yml", action_lock={"actions/checkout": sha})
    assert "WS007" not in {item.rule_id for item in findings}
