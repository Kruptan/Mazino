from workflow_sentinel.rules import analyze_workflow

def test_checkout_persist_credentials_defaults_to_warning():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'uses': 'actions/checkout@v4'}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert any(f.rule_id == 'WS005' for f in findings)

def test_checkout_persist_credentials_false_suppresses_warning():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'uses': 'actions/checkout@v4', 'with': {'persist-credentials': False}}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert 'WS005' not in {f.rule_id for f in findings}
