from workflow_sentinel.scanner import discover_workflows


def test_default_excluded_directories_are_skipped_at_any_depth(tmp_path):
    visible = tmp_path / "src" / "workflows" / "ci.yml"
    ignored = tmp_path / "src" / "vendor" / "nested" / "third-party.yml"
    visible.parent.mkdir(parents=True)
    ignored.parent.mkdir(parents=True)
    visible.write_text("jobs: {}\\n", encoding="utf-8")
    ignored.write_text("jobs: {}\\n", encoding="utf-8")
    assert discover_workflows(tmp_path) == [visible]


def test_custom_exclusion_applies_to_nested_directories(tmp_path):
    visible = tmp_path / "workflows" / "app" / "ci.yml"
    ignored = tmp_path / "workflows" / "app" / "fixtures" / "sample.yml"
    visible.parent.mkdir(parents=True)
    ignored.parent.mkdir(parents=True)
    visible.write_text("jobs: {}\\n", encoding="utf-8")
    ignored.write_text("jobs: {}\\n", encoding="utf-8")
    assert discover_workflows(tmp_path, exclude_dirs={"fixtures"}) == [visible]
