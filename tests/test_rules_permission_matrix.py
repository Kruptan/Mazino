import pytest

from workflow_sentinel.rules import analyze_workflow


@pytest.mark.parametrize(
    ("permissions", "expected"),
    [
        ("write-all", "high"),
        ({"contents": "write"}, "warning"),
        ({"contents": "read"}, None),
        ({}, None),
    ],
)
def test_workflow_permission_policy_matrix(permissions, expected):
    findings = analyze_workflow({"permissions": permissions, "jobs": {}}, "ci.yml")
    matches = [item for item in findings if item.rule_id == "WS002"]
    if expected is None:
        assert matches == []
    else:
        assert len(matches) == 1
        assert matches[0].severity == expected


def test_job_write_all_permission_is_high_severity():
    workflow = {"permissions": {"contents": "read"}, "jobs": {
        "deploy": {"permissions": "write-all", "steps": []}
    }}
    finding = next(item for item in analyze_workflow(workflow, "ci.yml")
                   if item.rule_id == "WS002")
    assert finding.severity == "high"
    assert finding.location == "jobs.deploy.permissions"
