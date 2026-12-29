from pathlib import Path
from tempfile import TemporaryDirectory

from hypothesis import given, settings, strategies as st

from workflow_sentinel.scanner import scan_file


SCALAR = st.one_of(st.none(), st.booleans(), st.integers(), st.text(max_size=30))


@settings(max_examples=40, derandomize=True)
@given(
    st.dictionaries(
        keys=st.text(alphabet="abcdefghijklmnopqrstuvwxyz", min_size=1, max_size=8),
        values=st.dictionaries(
            keys=st.sampled_from(["run", "uses", "name", "with"]),
            values=SCALAR,
            max_size=4,
        ),
        max_size=5,
    )
)
def test_valid_job_mappings_never_crash_scanner(steps):
    import yaml
    with TemporaryDirectory() as directory:
        workflow = Path(directory) / "generated.yml"
        workflow.write_text(yaml.safe_dump({"permissions": {"contents": "read"}, "jobs": {"generated": {"steps": [steps]}}}), encoding="utf-8")
        findings = scan_file(workflow)

    assert isinstance(findings, list)
