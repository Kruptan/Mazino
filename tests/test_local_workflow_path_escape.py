from pathlib import Path

from workflow_sentinel.scanner import scan


def test_local_reusable_workflow_cannot_escape_repository_root(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    caller = workflows / "caller.yml"
    outside = tmp_path.parent / "outside.yml"
    caller.write_text(
        "permissions: {contents: read}\njobs:\n  escape:\n    uses: ./.github/workflows/../../../outside.yml\n",
        encoding="utf-8",
    )
    outside.write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")

    findings = scan(caller)
    assert any(item.rule_id == "WS009" and "could not be resolved" in item.message for item in findings)
    assert not any(item.file == str(outside) for item in findings)
