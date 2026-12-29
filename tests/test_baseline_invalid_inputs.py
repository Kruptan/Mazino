import json
from pathlib import Path

import pytest

from workflow_sentinel.baseline import load_baseline


@pytest.mark.parametrize("payload", [
    "not-json",
    "[]",
    '{"version": 2, "fingerprints": []}',
    '{"version": 1}',
    '{"version": 1, "fingerprints": "not-a-list"}',
])
def test_baseline_rejects_malformed_or_unsupported_payloads(tmp_path: Path, payload: str):
    path = tmp_path / "baseline.json"
    path.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError):
        load_baseline(path)
