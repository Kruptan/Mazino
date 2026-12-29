from workflow_sentinel.rules import analyze_workflow


def test_uppercase_untrusted_context_is_detected():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"test": {"steps": [
        {"run": 'echo "${{ GITHUB.EVENT.PULL_REQUEST.TITLE }}"'}
    ]}}}
    assert "WS004" in {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}
