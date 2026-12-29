from workflow_sentinel.rules import analyze_workflow

def test_untrusted_context_in_run_is_detected():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'run': 'echo ${{ github.event.issue.title }}'}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert any(f.rule_id == 'WS004' for f in findings)

def test_environment_variable_reference_is_not_direct_interpolation():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'env': {'TITLE': 'safe value'}, 'run': 'echo "$TITLE"'}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert 'WS004' not in {f.rule_id for f in findings}

import pytest


@pytest.mark.parametrize(
    "expression",
    [
        "${{ github.event.issue.title }}",
        "${{ github.event.pull_request.head.ref }}",
        "${{ github.event.comment.body }}",
        "${{ github.event.review.body }}",
        "${{ github.event.head_commit.message }}",
        "${{ github.ref }}",
        "${{ github.ref_name }}",
        "${{ github.head_ref }}",
    ],
)
def test_additional_untrusted_contexts_are_detected(expression):
    workflow = {
        "permissions": {"contents": "read"},
        "jobs": {"test": {"steps": [{"run": f"echo {expression}"}]}},
    }
    findings = analyze_workflow(workflow, "ci.yml")
    assert any(f.rule_id == "WS004" for f in findings)
