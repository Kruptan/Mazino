from workflow_sentinel.config import apply_config
from workflow_sentinel.cli import to_sarif
from workflow_sentinel.rules import Finding


def test_config_ignore_glob_matches_windows_style_finding_path():
    finding = Finding("WS003", "warning", "mutable", "legacy\\workflows\\ci.yml", "jobs.build.uses")
    config = {"rules": {}, "ignore_paths": ["legacy/workflows/*.yml"]}

    assert apply_config([finding], config) == []


def test_sarif_artifact_uri_uses_forward_slashes():
    finding = Finding("WS003", "warning", "mutable", "workflows\\ci.yml", "jobs.build.uses")
    result = to_sarif([finding])["runs"][0]["results"][0]

    assert result["locations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "workflows/ci.yml"
