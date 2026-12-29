import json

from workflow_sentinel.cli import main


def test_combined_baseline_config_write_and_fail_on_contract(tmp_path):
    workflow = tmp_path / "ci.yml"
    workflow.write_text(
        "permissions:\n  contents: read\njobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n        with:\n          persist-credentials: false\n",
        encoding="utf-8",
    )
    baseline = tmp_path / "baseline.json"
    baseline.write_text('{"version": 1, "fingerprints": []}\n', encoding="utf-8")
    config = tmp_path / "config.yml"
    config.write_text("rules:\n  WS003:\n    severity: critical\n", encoding="utf-8")
    output = tmp_path / "report.json"

    result = main([
        str(workflow), "--baseline", str(baseline), "--config", str(config),
        "--write-baseline", str(tmp_path / "written.json"), "--fail-on", "critical",
        "--format", "json", "--output", str(output),
    ])

    assert result == 1
    assert json.loads(output.read_text(encoding="utf-8"))[0]["severity"] == "critical"
    assert json.loads((tmp_path / "written.json").read_text(encoding="utf-8"))["fingerprints"]
