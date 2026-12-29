import json

from workflow_sentinel.cli import main


def test_write_baseline_captures_findings_before_config_disables_them(tmp_path):
    workflow = tmp_path / "ci.yml"
    workflow.write_text(
        "permissions:\n  contents: read\njobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n        with:\n          persist-credentials: false\n",
        encoding="utf-8",
    )
    config = tmp_path / "config.yml"
    config.write_text("rules:\n  WS003:\n    enabled: false\n", encoding="utf-8")
    baseline = tmp_path / "baseline.json"

    assert main([str(workflow), "--config", str(config), "--write-baseline", str(baseline), "--format", "json"]) == 0
    assert json.loads(baseline.read_text(encoding="utf-8"))["fingerprints"]
