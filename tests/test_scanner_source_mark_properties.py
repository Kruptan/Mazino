from pathlib import Path
from tempfile import TemporaryDirectory

import yaml
from hypothesis import given, settings, strategies as st

from workflow_sentinel.scanner import scan_file


@settings(max_examples=35, derandomize=True)
@given(
    st.lists(
        st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=1, max_size=12),
        min_size=1,
        max_size=8,
        unique=True,
    )
)
def test_source_coordinates_remain_inside_generated_workflow(names):
    document = {
        "permissions": "write-all",
        "jobs": {
            "build": {
                "steps": [{"uses": f"actions/{name}@v4"} for name in names]
            }
        },
    }
    with TemporaryDirectory() as directory:
        workflow = Path(directory) / "generated.yml"
        workflow.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
        source_lines = workflow.read_text(encoding="utf-8").splitlines()
        findings = scan_file(workflow)

    assert findings
    for finding in findings:
        if finding.start_line is not None:
            assert 1 <= finding.start_line <= len(source_lines)
        if finding.start_column is not None:
            assert finding.start_column >= 1
