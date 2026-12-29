from pathlib import Path

from workflow_sentinel.scanner import scan_file


def test_explicit_key_can_override_merged_default(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "defaults: &defaults\n  permissions: {contents: read}\njobs:\n  build:\n    <<: *defaults\n    permissions: {contents: write}\n    steps: []\n",
        encoding="utf-8",
    )
    findings = scan_file(path)
    assert any(item.rule_id == "WS002" for item in findings)
