from pathlib import Path
import pytest
from workflow_sentinel.scanner import scan_file

def test_duplicate_yaml_mapping_keys_are_rejected(tmp_path: Path):
    path = tmp_path / "workflow.yml"
    path.write_text("permissions:\n  contents: read\n  contents: write\njobs: {}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate YAML key"):
        scan_file(path)
