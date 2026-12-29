from workflow_sentinel.rules import analyze_workflow


LOCKED = "a" * 40


def test_lockfile_accepts_exact_sha_and_flags_missing_or_mismatched_entries():
    workflow = {"jobs": {"build": {"steps": [
        {"uses": "actions/checkout@" + LOCKED},
        {"uses": "actions/setup-python@v5"},
        {"uses": "actions/cache@" + ("b" * 40)},
    ]}}}
    findings = analyze_workflow(workflow, "ci.yml", action_lock={"actions/checkout": LOCKED, "actions/cache": "c" * 40})
    lock_findings = [item for item in findings if item.rule_id == "WS007"]
    assert len(lock_findings) == 2
    assert "missing from the action lockfile" in lock_findings[0].message
    assert "does not match" in lock_findings[1].message


def test_lockfile_checks_reusable_workflow_references():
    workflow = {"jobs": {"deploy": {"uses": "acme/platform/.github/workflows/deploy.yml@v1"}}}
    findings = analyze_workflow(workflow, "ci.yml", action_lock={"acme/platform/.github/workflows/deploy.yml": LOCKED})
    assert any(item.rule_id == "WS007" for item in findings)


def test_empty_lockfile_rejects_all_external_references():
    workflow = {"jobs": {"build": {"steps": [{"uses": "actions/checkout@" + LOCKED}]}}}
    findings = analyze_workflow(workflow, "ci.yml", action_lock={})
    assert any(item.rule_id == "WS007" for item in findings)
