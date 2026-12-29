from workflow_sentinel.cli import main


def test_configured_severity_controls_fail_on_exit_code(tmp_path):
    workflow = tmp_path / "ci.yml"
    workflow.write_text(
        "permissions:\n  contents: read\njobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n        with:\n          persist-credentials: false\n",
        encoding="utf-8",
    )
    config = tmp_path / "config.yml"
    config.write_text("rules:\n  WS003:\n    severity: critical\n", encoding="utf-8")

    assert main([str(workflow), "--config", str(config), "--fail-on", "critical"]) == 1
