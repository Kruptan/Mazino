from pathlib import Path
import pytest
from workflow_sentinel.scanner import scan_file

def test_invalid_utf8_is_reported_as_value_error(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_bytes(b"jobs: \xff")
    with pytest.raises(ValueError, match="Cannot read workflow"):
        scan_file(path)
