from workflow_sentinel.cli import main

def test_cli_writes_report_to_output_file(tmp_path, capsys):
    workflow = tmp_path / 'clean.yml'
    workflow.write_text('permissions:\n  contents: read\njobs:\n  build:\n    steps: []\n', encoding='utf-8')
    output = tmp_path / 'report.json'
    assert main([str(workflow), '--format', 'json', '--output', str(output)]) == 0
    assert capsys.readouterr().out == ''
    assert output.read_text(encoding='utf-8') == '[]\n'
