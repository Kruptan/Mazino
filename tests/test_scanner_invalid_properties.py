from pathlib import Path

import pytest
from hypothesis import given, settings, strategies as st

from workflow_sentinel.scanner import scan_file


@settings(max_examples=30, derandomize=True)
@given(st.text(alphabet="[]{}:,-# abcdefghijklmnopqrstuvwxyz", min_size=1, max_size=60))
def test_non_mapping_yaml_documents_fail_with_value_error(tmp_path: Path, source: str):
    workflow = tmp_path / "invalid.yml"
    workflow.write_text(source, encoding="utf-8")

    try:
        import yaml
        document = yaml.safe_load(source)
    except yaml.YAMLError:
        with pytest.raises(ValueError, match="Cannot read workflow"):
            scan_file(workflow)
    else:
        if not isinstance(document, dict):
            with pytest.raises(ValueError, match="mapping"):
                scan_file(workflow)
