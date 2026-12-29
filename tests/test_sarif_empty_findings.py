from workflow_sentinel.cli import to_sarif


def test_empty_findings_produce_valid_empty_sarif_run():
    report = to_sarif([])
    assert report["version"] == "2.1.0"
    run = report["runs"][0]
    assert run["tool"]["driver"]["rules"] == []
    assert run["results"] == []
