from pathlib import Path

from workflow_sentinel.scanner import scan_file


def test_yaml_merge_defaults_can_be_overridden(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text(
        "defaults: &defaults\\n"
        "  permissions: read\\n"
        "workflow:\\n"
        "  <<: *defaults\\n"
        "  permissions: write-all\\n"
        "  jobs: {}\\n",
        encoding="utf-8",
    )

    # A valid YAML merge with an explicit override must not be rejected.
    assert scan_file(path)
