from workflow_sentinel.rules import analyze_workflow

def test_mutable_reusable_workflow_reference_is_reported():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"deploy": {"uses": "acme/platform/.github/workflows/deploy.yml@main"}}}
    findings = analyze_workflow(workflow, "ci.yml")
    assert any(f.rule_id == "WS003" and "deploy.yml@main" in f.message for f in findings)

def test_sha_pinned_reusable_workflow_reference_is_not_reported():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"deploy": {"uses": "acme/platform/.github/workflows/deploy.yml@0123456789abcdef0123456789abcdef01234567"}}}
    assert "WS003" not in {f.rule_id for f in analyze_workflow(workflow, "ci.yml")}
