from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


@pytest.mark.parametrize("severity", ["INFO", "Warning", "fatal", "", "unknown"])
def test_config_rejects_unsupported_severity_strings(tmp_path: Path, severity: str):
    config_path = tmp_path / "config.yml"
    config_path.write_text(f"rules:\\n  WS004:\\n    severity: '{severity}'\\n", encoding="utf-8")

    with pytest.raises(ValueError, match=r"WS004.severity must be one of"):
        load_config(config_path)

from pathlib import Path

import pytest

from workflow_sentinel.config import load_config


@pytest.mark.parametrize("severity", [None, 1, True, [], {}, ["high"]])
def test_config_rejects_non_string_severity_with_value_error(tmp_path: Path, severity):
    config_path = tmp_path / "config.yml"
    import yaml
    config_path.write_text(yaml.safe_dump({"rules": {"WS004": {"severity": severity}}}), encoding="utf-8")

    with pytest.raises(ValueError, match=r"WS004.severity must be one of"):
        load_config(config_path)
