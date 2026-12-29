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


def test_cli_lists_machine_readable_rule_catalog(capsys):
    from workflow_sentinel.cli import main

    assert main(["--list-rules"]) == 0
    import json
    catalog = json.loads(capsys.readouterr().out)
    assert {item["id"] for item in catalog} == {f"WS{i:03d}" for i in range(1, 8)}
    assert all(item["title"] and item["remediation"] for item in catalog)


def test_scan_file_preserves_yaml_start_and_end_marks(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("permissions: write-all\\njobs: {}\\n", encoding="utf-8")
    finding = next(item for item in scan_file(path) if item.rule_id == "WS002")
    assert finding.start_line == 1
    assert finding.start_column == 14
    assert finding.end_line == 1
    assert finding.end_column > finding.start_column


def test_sarif_includes_end_line_and_column(tmp_path: Path):
    from workflow_sentinel.cli import to_sarif

    path = tmp_path / "workflow.yml"
    path.write_text("permissions: write-all\\njobs: {}\\n", encoding="utf-8")
    finding = next(item for item in scan_file(path) if item.rule_id == "WS002")
    region = to_sarif([finding])["runs"][0]["results"][0]["locations"][0]["physicalLocation"]["region"]
    assert region["startLine"] == 1
    assert region["endLine"] == 1
    assert region["endColumn"] > region["startColumn"]
