from workflow_sentinel.cli import main


def test_fail_on_high_returns_nonzero_for_high_finding(tmp_path):
    workflow = tmp_path / "high.yml"
    workflow.write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")
    assert main([str(workflow), "--fail-on", "high"]) == 1
