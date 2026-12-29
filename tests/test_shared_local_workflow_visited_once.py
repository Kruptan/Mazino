from pathlib import Path

from workflow_sentinel.scanner import scan


def test_shared_local_reusable_workflow_is_scanned_once(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    caller = workflows / "caller.yml"
    callee = workflows / "shared.yml"
    caller.write_text(
        "permissions: {contents: read}\njobs:\n  first:\n    uses: ./.github/workflows/shared.yml\n  second:\n    uses: ./.github/workflows/shared.yml\n",
        encoding="utf-8",
    )
    callee.write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")

    findings = scan(caller)
    assert sum(item.rule_id == "WS002" and item.file == ".github/workflows/shared.yml" for item in findings) == 1
