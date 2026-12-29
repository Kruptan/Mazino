from workflow_sentinel.rules import analyze_workflow

def test_untrusted_context_in_run_is_detected():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'run': 'echo ${{ github.event.issue.title }}'}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert any(f.rule_id == 'WS004' for f in findings)

def test_environment_variable_reference_is_not_direct_interpolation():
    workflow = {'permissions': {'contents': 'read'}, 'jobs': {'test': {'steps': [{'env': {'TITLE': 'safe value'}, 'run': 'echo "$TITLE"'}]}}}
    findings = analyze_workflow(workflow, 'ci.yml')
    assert 'WS004' not in {f.rule_id for f in findings}