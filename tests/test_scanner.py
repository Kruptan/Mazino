from pathlib import Path
import pytest
from workflow_sentinel.rules import analyze_workflow
from workflow_sentinel.scanner import scan_file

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
