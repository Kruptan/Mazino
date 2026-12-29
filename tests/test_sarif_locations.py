from pathlib import Path

from workflow_sentinel.scanner import scan_file


def test_finding_has_exact_yaml_source_coordinates(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "permissions: read\n"
        "jobs:\n"
        "  build:\n"
        "    steps:\n"
        "      - run: echo \"${{ github.event.pull_request.title }}\"\n",
        encoding="utf-8",
    )

    finding = next(item for item in scan_file(path) if item.rule_id == "WS004")
    assert finding.start_line == 5
    assert finding.start_column is not None
    assert finding.start_column > 1
