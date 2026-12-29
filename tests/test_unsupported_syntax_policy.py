from workflow_sentinel.rules import analyze_workflow


def test_dynamic_uses_expression_is_not_misreported_as_a_pinned_reference():
    expression = "$" + "{{ inputs.action }}"
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": [{"uses": expression}]}}}

    assert analyze_workflow(workflow, "ci.yml") == []


def test_matrix_constructed_uses_expression_is_not_expanded():
    expression = "$" + "{{ matrix.action }}"
    workflow = {
        "permissions": {"contents": "read"},
        "jobs": {
            "build": {
                "strategy": {"matrix": {"action": ["actions/checkout@v4"]}},
                "steps": [{"uses": expression}],
            }
        },
    }

    assert analyze_workflow(workflow, "ci.yml") == []


def test_non_mapping_job_and_non_list_steps_are_skipped_safely():
    workflow = {
        "permissions": {"contents": "read"},
        "jobs": {
            "invalid": "not a job mapping",
            "also-invalid": {"steps": {"run": "echo unsafe"}},
        },
    }

    assert analyze_workflow(workflow, "ci.yml") == []


def test_non_mapping_step_is_skipped_without_crashing():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": ["not a step mapping"]}}}

    assert analyze_workflow(workflow, "ci.yml") == []
