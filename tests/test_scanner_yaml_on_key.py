from pathlib import Path

from workflow_sentinel.scanner import scan_file


def test_pull_request_target_is_detected_from_real_yaml_on_key(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "on:\\n"
        "  pull_request_target:\\n"
        "jobs:\\n"
        "  build:\\n"
        "    steps:\\n"
        "      - uses: actions/checkout@v4\\n"
        "        with:\\n"
        "          ref: refs/pull/123/head\\n",
        encoding="utf-8",
    )

    assert "WS006" in {finding.rule_id for finding in scan_file(path)}
