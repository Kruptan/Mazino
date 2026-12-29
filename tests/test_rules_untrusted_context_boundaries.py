from workflow_sentinel.rules import analyze_workflow


def _finding_ids(expression):
    workflow = {
        "permissions": {"contents": "read"},
        "jobs": {"test": {"steps": [{"run": f"printf '%s' '{expression}'"}]}},
    }
    return {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}


def test_documented_untrusted_event_fields_are_detected_case_insensitively():
    assert "WS004" in _finding_ids("${{ GITHUB.EVENT.PULL_REQUEST.BODY }}")


def test_non_user_controlled_github_metadata_is_not_flagged():
    for expression in (
        "${{ github.repository }}",
        "${{ github.workflow }}",
        "${{ github.event_name }}",
        "${{ github.actor }}",
    ):
        assert "WS004" not in _finding_ids(expression)
