import importlib
import logging
from unittest import mock

import pytest


@pytest.fixture
def instrumentation(monkeypatch):
    module = importlib.import_module("aprsd_glitchtip_extension.instrumentation")
    init = mock.Mock()
    monkeypatch.setattr(module.sentry_sdk, "init", init)
    return module


def test_initialize_uses_glitchtip_environment(monkeypatch, instrumentation):
    monkeypatch.setenv("GLITCHTIP_DSN", "https://public@glitchtip.example/7")
    monkeypatch.setenv("SENTRY_ENVIRONMENT", "production")
    monkeypatch.setenv("SENTRY_RELEASE", "aprsd@4.2.4")
    monkeypatch.setenv("SENTRY_TRACES_SAMPLE_RATE", "0.01")

    instrumentation.initialize()

    instrumentation.sentry_sdk.init.assert_called_once()
    kwargs = instrumentation.sentry_sdk.init.call_args.kwargs
    assert kwargs["dsn"] == "https://public@glitchtip.example/7"
    assert kwargs["environment"] == "production"
    assert kwargs["release"] == "aprsd@4.2.4"
    assert kwargs["traces_sample_rate"] == 0.01
    assert any(
        isinstance(integration, instrumentation.LoggingIntegration)
        for integration in kwargs["integrations"]
    )


def test_initialize_skips_when_disabled(monkeypatch, instrumentation):
    monkeypatch.setenv("GLITCHTIP_DSN", "https://public@glitchtip.example/7")
    monkeypatch.setenv("APRSD_GLITCHTIP_ENABLED", "false")

    instrumentation.initialize()

    instrumentation.sentry_sdk.init.assert_not_called()


def test_initialize_skips_without_dsn(monkeypatch, instrumentation, caplog):
    monkeypatch.delenv("GLITCHTIP_DSN", raising=False)
    monkeypatch.delenv("SENTRY_DSN", raising=False)
    caplog.set_level(logging.INFO, logger="APRSD")

    instrumentation.initialize()

    instrumentation.sentry_sdk.init.assert_not_called()
    assert "DSN is not configured" in caplog.text
