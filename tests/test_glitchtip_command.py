import importlib
from unittest import mock

import pytest

pytest.importorskip("aprsd.client.client")

from aprsd import exception  # noqa: E402
from aprsd.main import cli  # noqa: E402
from click.testing import CliRunner  # noqa: E402

import aprsd_glitchtip_extension  # noqa: E402

# Importing the package registers the "glitchtip" group on aprsd's CLI, and
# importing the command module adds the subcommand to that group.
glitchtip_cmd = importlib.import_module("aprsd_glitchtip_extension.cmds.glitchtip")


@pytest.fixture
def conf_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        aprsd_glitchtip_extension, "__version__", "0.0.0", raising=False
    )
    monkeypatch.setattr(glitchtip_cmd.utils, "_check_version", lambda: (0, "ok"))
    config = tmp_path / "aprsd.conf"
    config.write_text("[DEFAULT]\nowner_callsign = N0CALL\n")
    return str(config)


def test_exits_when_client_cannot_be_created(conf_file, monkeypatch):
    monkeypatch.setattr(
        glitchtip_cmd,
        "APRSDClient",
        mock.Mock(side_effect=exception.MissingConfigOptionException("no callsign")),
    )

    result = CliRunner().invoke(
        cli.commands["glitchtip"], ["glitchtip", "-c", conf_file]
    )

    assert isinstance(result.exception, SystemExit)
    assert result.exception.code == -1


def test_exits_when_login_fails(conf_file, monkeypatch):
    client = mock.Mock()
    client.login_success.return_value = False
    client.login_failure.return_value = "Login failed"
    monkeypatch.setattr(glitchtip_cmd, "APRSDClient", mock.Mock(return_value=client))

    result = CliRunner().invoke(
        cli.commands["glitchtip"], ["glitchtip", "-c", conf_file]
    )

    assert isinstance(result.exception, SystemExit)
    assert result.exception.code == -1
    assert "Login failed" in result.output
