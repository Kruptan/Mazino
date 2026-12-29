import pytest

from workflow_sentinel.cli import main


def test_help_flag_prints_usage_and_exits_successfully(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    output = capsys.readouterr().out
    assert "usage:" in output.lower()
    assert "--format" in output
    assert "--baseline" in output
