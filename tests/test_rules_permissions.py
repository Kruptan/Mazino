from workflow_sentinel.rules import analyze_workflow

def test_write_all_workflow_permissions_are_high_severity():
    findings = analyze_workflow({'permissions': 'write-all', 'jobs': {}}, 'ci.yml')
    assert any(f.rule_id == 'WS002' and f.severity == 'high' for f in findings)

def test_job_write_all_permissions_are_reported():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'deploy': {'permissions': 'write-all'}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert any(f.rule_id == 'WS002' and f.location == 'jobs.deploy.permissions' for f in findings)

def test_read_only_workflow_permissions_do_not_trigger_write_warning():
    workflow = {'permissions': {'contents': 'read', 'issues': 'none'}, 'jobs': {'test': {'steps': []}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert 'WS002' not in {f.rule_id for f in findings}
