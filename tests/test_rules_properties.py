from hypothesis import given, settings, strategies as st

from workflow_sentinel.rules import analyze_workflow


@settings(max_examples=50, derandomize=True)
@given(
    st.dictionaries(
        keys=st.text(min_size=1, max_size=12),
        values=st.dictionaries(
            keys=st.sampled_from(["runs-on", "permissions", "steps", "uses", "name"]),
            values=st.one_of(
                st.none(),
                st.booleans(),
                st.text(max_size=80),
                st.lists(st.dictionaries(
                    keys=st.sampled_from(["uses", "run", "with"]),
                    values=st.one_of(st.text(max_size=80), st.dictionaries(st.text(max_size=10), st.text(max_size=20))),
                    max_size=3,
                ), max_size=4),
            ),
            max_size=4,
        ),
        max_size=6,
    )
)
def test_rule_engine_is_stable_for_generated_workflow_mappings(jobs):
    workflow = {"permissions": {"contents": "read"}, "jobs": jobs}
    first = analyze_workflow(workflow, "generated.yml")
    second = analyze_workflow(workflow, "generated.yml")
    assert first == second
    assert all(finding.rule_id.startswith("WS") for finding in first)
    assert all(finding.severity in {"info", "warning", "high", "critical"} for finding in first)
