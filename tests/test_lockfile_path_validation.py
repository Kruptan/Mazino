import json
from pathlib import Path

import pytest

from workflow_sentinel.lockfile import load_lockfile, valid_dependency_name


@pytest.mark.parametrize(
    "name",
    [
        "actions/checkout",
        "actions/setup-python",
        "acme/platform/.github/workflows/deploy.yml",
        "Acme/Platform/.github/workflows/Deploy.yml",
    ],
)
def test_dependency_path_accepts_valid_case_preserving_paths(name: str):
    assert valid_dependency_name(name)


@pytest.mark.parametrize(
    "name",
    [
        "",
        " actions/checkout",
        "actions/checkout ",
        "actions//checkout",
        "actions/../checkout",
        "actions/checkout/../../other",
        "actions\\checkout",
        "actions/checkout@v4",
        "actions/checkout with spaces",
    ],
)
def test_dependency_path_rejects_ambiguous_or_unsafe_paths(name: str):
    assert not valid_dependency_name(name)


def test_lockfile_rejects_invalid_dependency_key_with_actionable_error(tmp_path: Path):
    path = tmp_path / "lock.json"
    path.write_text(
        json.dumps({"version": 1, "actions": {" actions/checkout": "a" * 40}}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="valid dependency path"):
        load_lockfile(path)


def test_lockfile_preserves_dependency_path_casing(tmp_path: Path):
    path = tmp_path / "lock.json"
    key = "Acme/Platform/.github/workflows/Deploy.yml"
    path.write_text(json.dumps({"version": 1, "actions": {key: "A" * 40}}), encoding="utf-8")

    assert list(load_lockfile(path)) == [key]
