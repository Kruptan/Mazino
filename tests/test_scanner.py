from pathlib import Path
import pytest
from workflow_sentinel.rules import analyze_workflow
from workflow_sentinel.scanner import discover_workflows, scan_file

def test_flags_mutable_action_reference():
    workflow = {"jobs": {"build": {"steps": [{"uses": "actions/checkout@v4"}]}}}
    assert "WS003" in {f.rule_id for f in analyze_workflow(workflow, "ci.yml")}

def test_flags_untrusted_expression_in_run():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": [
        {"run": 'echo "${{ github.event.pull_request.title }}"'}]}}}
    assert any(f.rule_id == "WS004" and f.severity == "high" for f in analyze_workflow(workflow, "ci.yml"))

def test_explicit_read_permissions_avoid_missing_permissions_warning():
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": []}}}
    assert "WS001" not in {f.rule_id for f in analyze_workflow(workflow, "ci.yml")}

def test_scan_file_rejects_non_mapping(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("- not-a-workflow", encoding="utf-8")
    with pytest.raises(ValueError, match="mapping"):
        scan_file(path)

def test_detects_pr_target_checkout_pattern():
    workflow = {"on": {"pull_request_target": {}}, "permissions": {"contents": "write"},
        "jobs": {"build": {"steps": [{"uses": "actions/checkout@v4",
        "with": {"ref": "refs/pull/1/head"}}]}}}
    assert "WS006" in {f.rule_id for f in analyze_workflow(workflow, "ci.yml")}


def test_sarif_output_has_rule_metadata_and_severity():
    from workflow_sentinel.cli import to_sarif
    findings = analyze_workflow(
        {"permissions": "write-all", "jobs": {}},
        "ci.yml",
    )
    report = to_sarif(findings)
    run = report["runs"][0]
    assert report["version"] == "2.1.0"
    assert run["tool"]["driver"]["name"] == "workflow-sentinel"
    assert run["tool"]["driver"]["rules"][0]["id"] == "WS002"
    assert run["results"][0]["ruleId"] == "WS002"
    assert run["results"][0]["level"] == "error"


def test_cli_version_flag(capsys):
    from workflow_sentinel import __version__
    from workflow_sentinel.cli import main
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_discovery_honors_custom_excluded_directory_names(tmp_path: Path):
    keep = tmp_path / "workflows" / "project" / "ci.yml"
    skip = tmp_path / "workflows" / "fixtures" / "sample.yml"
    keep.parent.mkdir(parents=True)
    skip.parent.mkdir(parents=True)
    keep.write_text("jobs: {}\n", encoding="utf-8")
    skip.write_text("jobs: {}\n", encoding="utf-8")

    assert discover_workflows(tmp_path, exclude_dirs={"fixtures"}) == [keep]


def test_valid_expiring_suppression_hides_only_matching_finding(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="accepted for migration" expires=2099-12-31\\njobs: {}\\n',
        encoding="utf-8",
    )
    assert "WS002" not in {item.rule_id for item in scan_file(path)}


def test_expired_suppression_keeps_finding_and_reports_diagnostic(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        'permissions: write-all # workflow-sentinel: ignore WS002 reason="temporary exception" expires=2000-01-01\\njobs: {}\\n',
        encoding="utf-8",
    )
    ids = {item.rule_id for item in scan_file(path)}
    assert {"WS002", "WS008"} <= ids


def test_malformed_suppression_is_reported(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("# workflow-sentinel: ignore WS002\\npermissions: write-all\\njobs: {}\\n", encoding="utf-8")
    assert "WS008" in {item.rule_id for item in scan_file(path)}
