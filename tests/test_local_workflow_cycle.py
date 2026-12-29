from pathlib import Path

from workflow_sentinel.scanner import scan


def test_recursive_local_workflow_reference_is_visited_once(tmp_path: Path):
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    workflow = workflows / "recursive.yml"
    workflow.write_text(
        "on: push\npermissions: {contents: read}\njobs:\n  recurse:\n    uses: ./.github/workflows/recursive.yml\n",
        encoding="utf-8",
    )
    assert scan(workflow) == []
