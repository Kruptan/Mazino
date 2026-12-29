from pathlib import Path

from workflow_sentinel.scanner import scan


def test_scan_reports_repository_relative_workflow_paths(tmp_path: Path):
    repository = tmp_path / "checkout"
    workflows = repository / ".github" / "workflows"
    workflows.mkdir(parents=True)
    (workflows / "ci.yml").write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")

    findings = scan(workflows)

    assert findings
    assert {item.file for item in findings} == {".github/workflows/ci.yml"}
    assert str(tmp_path) not in findings[0].file
