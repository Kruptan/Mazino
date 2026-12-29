from pathlib import Path

import pytest

from scripts.generate_action_lockfile import collect


def test_collects_pinned_step_and_reusable_workflow_refs(tmp_path: Path):
    (tmp_path / "ci.yml").write_text(
        "jobs:\\n  call:\\n    uses: org/repo/.github/workflows/ci.yml@"
        + "a" * 40
        + "\\n    steps:\\n      - uses: actions/checkout@"
        + "b" * 40
        + "\\n      - uses: actions/setup-python@v5\\n",
        encoding="utf-8",
    )
    assert collect(tmp_path) == {
        "actions/checkout": "b" * 40,
        "org/repo/.github/workflows/ci.yml": "a" * 40,
    }


def test_conflicting_pins_fail_closed(tmp_path: Path):
    (tmp_path / "one.yml").write_text(
        "jobs:\\n  a:\\n    steps:\\n      - uses: org/action@" + "a" * 40,
        encoding="utf-8",
    )
    (tmp_path / "two.yml").write_text(
        "jobs:\\n  b:\\n    steps:\\n      - uses: org/action@" + "b" * 40,
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Conflicting"):
        collect(tmp_path)
