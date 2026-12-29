from workflow_sentinel.cli import to_sarif
from workflow_sentinel.rules import Finding


def test_successful_sarif_includes_successful_invocation_metadata():
    finding = Finding("WS002", "high", "broad permissions", "ci.yml", "permissions")
    report = to_sarif([finding])
    run = report["runs"][0]

    assert run["invocations"] == [{"executionSuccessful": True}]
    assert len(run["results"]) == 1
    assert run["invocations"][0].get("toolExecutionNotifications", []) == []
