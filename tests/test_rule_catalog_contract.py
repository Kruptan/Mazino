from workflow_sentinel.rules import RULE_CATALOG


def test_rule_catalog_ids_are_unique_and_stable_format():
    rule_ids = [rule["id"] for rule in RULE_CATALOG]
    assert len(rule_ids) == len(set(rule_ids))
    assert all(len(rule_id) == 5 and rule_id.startswith("WS") and rule_id[2:].isdigit()
               for rule_id in rule_ids)


def test_rule_catalog_entries_have_actionable_metadata():
    required = {"id", "severity", "title", "description", "remediation"}
    for rule in RULE_CATALOG:
        assert required <= rule.keys()
        assert rule["severity"] in {"info", "warning", "high", "critical"}
        assert rule["title"].strip()
        assert rule["description"].strip()
        assert rule["remediation"].strip()
