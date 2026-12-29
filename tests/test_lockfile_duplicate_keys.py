import json
from pathlib import Path

import pytest

from workflow_sentinel.lockfile import load_lockfile


def test_duplicate_action_lockfile_key_is_rejected(tmp_path: Path):
    path = tmp_path / "actions.json"
    sha = "a" * 40
    path.write_text(
        json.dumps({"version": 1, "actions": {"actions/checkout": sha}})[:-2]
        + f', "actions/checkout": "{sha}"}}',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="duplicate JSON key"):
        load_lockfile(path)


def test_duplicate_nested_json_keys_are_rejected(tmp_path: Path):
    path = tmp_path / "actions.json"
    path.write_text('{"version":1,"actions":{"actions/checkout":"' + "a" * 40 + '","actions/checkout":"' + "b" * 40 + '"}}', encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate JSON key"):
        load_lockfile(path)
