from pathlib import Path

from workflow_sentinel.baseline import filter_new_findings, fingerprint, load_baseline, write_baseline
from workflow_sentinel.rules import Finding


def finding(rule="WS003", file="ci.yml", location="jobs.build.steps[0].uses"):
    return Finding(rule, "warning", "mutable reference", file, location)


def test_baseline_round_trip_and_filter_only_known_findings(tmp_path: Path):
    path = tmp_path / "baseline.json"
    known = finding()
    new = finding(rule="WS004")
    write_baseline(path, [known])
    fingerprints = load_baseline(path)

    assert fingerprints == {fingerprint(known)}
    assert filter_new_findings([known, new], fingerprints) == [new]


def test_baseline_fingerprint_is_stable_and_location_sensitive():
    assert fingerprint(finding()) == fingerprint(finding())
    assert fingerprint(finding()) != fingerprint(finding(location="jobs.other.steps[0].uses"))
