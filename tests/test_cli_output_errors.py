from workflow_sentinel.cli import main

def test_unwritable_output_path_returns_error_code(tmp_path, capsys):
    workflow = tmp_path / "clean.yml"
    workflow.write_text("permissions:\n  contents: read\njobs:\n  build:\n    steps: []\n", encoding="utf-8")
    output = tmp_path / "missing" / "report.json"
    assert main([str(workflow), "--format", "json", "--output", str(output)]) == 2
    assert "Cannot write output" in capsys.readouterr().err
