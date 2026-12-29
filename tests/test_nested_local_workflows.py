from pathlib import Path

from workflow_sentinel.scanner import scan


def test_scan_expands_nested_local_reusable_workflow_chain(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    caller = workflows / "caller.yml"
    middle = workflows / "middle.yml"
    leaf = workflows / "leaf.yml"
    caller.write_text(
        "permissions: {contents: read}\njobs:\n  middle:\n    uses: ./.github/workflows/middle.yml\n",
        encoding="utf-8",
    )
    middle.write_text(
        "permissions: {contents: read}\njobs:\n  leaf:\n    uses: ./.github/workflows/leaf.yml\n",
        encoding="utf-8",
    )
    leaf.write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")

    findings = scan(caller)
    assert sum(item.rule_id == "WS002" for item in findings) == 1
    assert any(item.file == ".github/workflows/leaf.yml" and item.rule_id == "WS002" for item in findings)
