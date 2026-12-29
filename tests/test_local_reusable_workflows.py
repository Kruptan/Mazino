from pathlib import Path

from workflow_sentinel.scanner import scan


def test_scan_expands_local_reusable_workflow(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    caller = workflows / "caller.yml"
    callee = workflows / "reusable.yml"
    caller.write_text(
        "on: push\npermissions:\n  contents: read\njobs:\n  call:\n    uses: ./.github/workflows/reusable.yml\n",
        encoding="utf-8",
    )
    callee.write_text("permissions:\n  contents: read\njobs:\n  build:\n    steps: []\n", encoding="utf-8")
    assert scan(caller) == []


def test_scan_reports_missing_local_reusable_workflow(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    caller = workflows / "caller.yml"
    caller.write_text(
        "on: push\njobs:\n  call:\n    uses: ./.github/workflows/missing.yml\n",
        encoding="utf-8",
    )
    assert any(item.rule_id == "WS009" for item in scan(caller))
