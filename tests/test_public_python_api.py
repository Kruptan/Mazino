from dataclasses import fields

import workflow_sentinel
from workflow_sentinel import Finding, analyze_workflow, scan


def test_package_root_exports_documented_public_api():
    assert workflow_sentinel.__version__ == "0.1.0"
    assert callable(scan)
    assert callable(analyze_workflow)
    assert Finding.__name__ == "Finding"


def test_finding_public_fields_remain_stable():
    assert [item.name for item in fields(Finding)] == [
        "rule_id",
        "severity",
        "message",
        "file",
        "location",
        "start_line",
        "start_column",
        "end_line",
        "end_column",
    ]


def test_rule_engine_returns_public_finding_records():
    findings = analyze_workflow({"permissions": "write-all", "jobs": {}}, "ci.yml")

    assert findings
    assert isinstance(findings[0], Finding)
