from workflow_sentinel.baseline import write_baseline
from workflow_sentinel.cli import main
from workflow_sentinel.rules import Finding


def test_baseline_suppresses_known_finding_in_combined_pipeline(tmp_path, capsys):
    workflow = tmp_path / "ci.yml"
    workflow.write_text(
        "permissions:\n  contents: read\njobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n        with:\n          persist-credentials: false\n",
        encoding="utf-8",
    )
    expected = Finding("WS003", "warning", "mutable", str(workflow), "jobs.build.steps[0].uses")
    baseline = tmp_path / "baseline.json"
    write_baseline(baseline, [expected])
    config = tmp_path / "config.yml"
    config.write_text("rules:\n  WS003:\n    severity: critical\n", encoding="utf-8")

    assert main([str(workflow), "--baseline", str(baseline), "--config", str(config), "--format", "json"]) == 0
    assert capsys.readouterr().out.strip() == "[]"
