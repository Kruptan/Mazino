import json

from workflow_sentinel.cli import main


def test_scan_error_is_reported_as_sarif_tool_execution_notification(tmp_path, capsys):
    workflow = tmp_path / "broken.yml"
    workflow.write_text("jobs: [unterminated\n", encoding="utf-8")

    assert main([str(workflow), "--format", "sarif"]) == 2
    report = json.loads(capsys.readouterr().out)
    invocation = report["runs"][0]["invocations"][0]

    assert invocation["executionSuccessful"] is False
    assert invocation["toolExecutionNotifications"][0]["level"] == "error"
    assert "Cannot read workflow" in invocation["toolExecutionNotifications"][0]["message"]["text"]
    assert report["runs"][0]["results"] == []
