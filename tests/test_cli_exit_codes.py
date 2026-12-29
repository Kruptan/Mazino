from workflow_sentinel.cli import main

def test_fail_on_warning_returns_nonzero_for_warning(tmp_path):
    workflow = tmp_path / 'warning.yml'
    workflow.write_text('jobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n', encoding='utf-8')
    assert main([str(workflow), '--fail-on', 'warning']) == 1

def test_fail_on_critical_allows_warning_only_findings(tmp_path):
    workflow = tmp_path / 'warning.yml'
    workflow.write_text('jobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n', encoding='utf-8')
    assert main([str(workflow), '--fail-on', 'critical']) == 0
