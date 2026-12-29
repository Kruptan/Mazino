from workflow_sentinel.rules import analyze_workflow

def finding_ids(reference):
    workflow = {"permissions": {"contents": "read"}, "jobs": {"build": {"steps": [{"uses": f"actions/checkout@{reference}"}]}}}
    return {item.rule_id for item in analyze_workflow(workflow, "ci.yml")}

def test_full_length_commit_sha_is_accepted():
    assert "WS003" not in finding_ids("0123456789abcdef0123456789abcdef01234567")

def test_short_commit_hash_is_reported():
    assert "WS003" in finding_ids("0123456789abcdef")

def test_tag_reference_is_reported():
    assert "WS003" in finding_ids("v4")
