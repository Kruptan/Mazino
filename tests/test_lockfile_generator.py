from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

_SCRIPT = Path(__file__).parents[1] / "scripts" / "generate_action_lockfile.py"
_SPEC = spec_from_file_location("generate_action_lockfile", _SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
collect = _MODULE.collect


def test_collects_pinned_step_and_reusable_workflow_refs(tmp_path: Path):
    workflow = tmp_path / "ci.yml"
    workflow.write_text(
        "jobs:\n  build:\n    uses: org/repo/.github/workflows/build.yml@"
        + "a" * 40
        + "\n    steps:\n      - uses: actions/checkout@"
        + "b" * 40
        + "\n",
        encoding="utf-8",
    )
    refs = collect([workflow])
    assert len(refs) == 2
    assert all(len(sha) == 40 for sha in refs.values())


def test_ignores_mutable_refs_in_template_output(tmp_path: Path):
    workflow = tmp_path / "ci.yml"
    workflow.write_text("jobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n", encoding="utf-8")
    assert collect([workflow]) == {}
