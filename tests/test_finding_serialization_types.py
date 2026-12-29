from typing import get_type_hints

from workflow_sentinel.rules import Finding


def test_finding_dict_annotation_allows_optional_numeric_coordinates():
    annotation = get_type_hints(Finding.to_dict)["return"]
    assert annotation == dict[str, object]
    finding = Finding("WS001", "warning", "message", "ci.yml", "permissions", 1, 2, 1, 12)
    assert finding.to_dict()["start_line"] == 1
