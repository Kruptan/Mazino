from workflow_sentinel.rules import analyze_workflow


def test_non_mapping_jobs_container_is_handled_without_crashing():
    workflow = {"permissions": {"contents": "read"}, "jobs": ["build", None]}
    assert analyze_workflow(workflow, "ci.yml") == []


def test_non_mapping_job_and_step_values_are_ignored_safely():
    workflow = {
        "permissions": {"contents": "read"},
        "jobs": {
            "broken": None,
            "build": {"steps": ["not-a-step-mapping", None, 42]},
        },
    }
    assert analyze_workflow(workflow, "ci.yml") == []


def test_non_mapping_permissions_do_not_trigger_mapping_iteration_errors():
    workflow = {"permissions": ["read"], "jobs": {}}
    assert analyze_workflow(workflow, "ci.yml") == []
