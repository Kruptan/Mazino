import json
from pathlib import Path

import pytest

from workflow_sentinel.baseline import load_baseline


@pytest.mark.parametrize("fingerprint", ["g" * 64, "a" * 63, "a" * 65, "not-a-hash"])
def test_baseline_rejects_non_sha256_fingerprints(tmp_path: Path, fingerprint: str):
    path = tmp_path / "baseline.json"
    path.write_text(json.dumps({"version": 1, "fingerprints": [fingerprint]}), encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid fingerprints"):
        load_baseline(path)


def test_baseline_accepts_uppercase_hex_fingerprint(tmp_path: Path):
    path = tmp_path / "baseline.json"
    value = "A" * 64
    path.write_text(json.dumps({"version": 1, "fingerprints": [value]}), encoding="utf-8")
    assert load_baseline(path) == {value}
