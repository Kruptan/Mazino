from pathlib import Path

from workflow_sentinel.baseline import fingerprint
from workflow_sentinel.scanner import scan


def test_baseline_fingerprint_is_stable_across_checkout_roots(tmp_path: Path):
    fingerprints = []
    for root_name in ("checkout-a", "checkout-b"):
        workflows = tmp_path / root_name / ".github" / "workflows"
        workflows.mkdir(parents=True)
        (workflows / "ci.yml").write_text("permissions: write-all\njobs: {}\n", encoding="utf-8")
        fingerprints.append({fingerprint(item) for item in scan(workflows)})

    assert fingerprints[0] == fingerprints[1]
