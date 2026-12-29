import json
from workflow_sentinel.cli import main

def test_json_output_contains_finding_fields(tmp_path, capsys):
    workflow = tmp_path / 'ci.yml'
    workflow.write_text('jobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n', encoding='utf-8')
    assert main([str(workflow), '--format', 'json', '--fail-on', 'critical']) == 0
    findings = json.loads(capsys.readouterr().out)
    assert findings
    assert {'rule_id', 'severity', 'message', 'file', 'location'} <= findings[0].keys()

def test_json_output_is_empty_array_for_clean_workflow(tmp_path, capsys):
    workflow = tmp_path / 'clean.yml'
    workflow.write_text('permissions:\n  contents: read\njobs:\n  build:\n    steps: []\n', encoding='utf-8')
    assert main([str(workflow), '--format', 'json']) == 0
    assert json.loads(capsys.readouterr().out) == []
