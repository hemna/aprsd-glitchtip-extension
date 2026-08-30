import logging
import os

import sentry_sdk
from sentry_sdk.integrations.excepthook import ExcepthookIntegration
from sentry_sdk.integrations.logging import LoggingIntegration
from sentry_sdk.integrations.threading import ThreadingIntegration

LOG = logging.getLogger("APRSD")


def _env_bool(name, default=True):
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() not in {"0", "false", "no", "off"}


def _env_float(name, default):
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return float(value)
    except ValueError:
        LOG.warning("Ignoring invalid %s value", name)
        return default


def initialize():
    """Initialize Sentry SDK using APRSD/GlitchTip environment settings."""
    if not _env_bool("APRSD_GLITCHTIP_ENABLED"):
        LOG.info("GlitchTip instrumentation is disabled")
        return False

    dsn = os.getenv("APRSD_GLITCHTIP_DSN") or os.getenv("GLITCHTIP_DSN")
    if not dsn:
        dsn = os.getenv("SENTRY_DSN")
    if not dsn:
        LOG.info("GlitchTip DSN is not configured")
        return False

    integrations = [
        LoggingIntegration(
            level=logging.INFO,
            event_level=logging.ERROR,
        ),
        ExcepthookIntegration(),
        ThreadingIntegration(propagate_scope=True),
    ]
    kwargs = {
        "dsn": dsn,
        "integrations": integrations,
        "traces_sample_rate": _env_float("APRSD_GLITCHTIP_TRACES_SAMPLE_RATE", 0.01),
    }
    for option, env_name in (
        ("environment", "SENTRY_ENVIRONMENT"),
        ("release", "SENTRY_RELEASE"),
    ):
        value = os.getenv(env_name)
        if value:
            kwargs[option] = value

    sentry_sdk.init(**kwargs)
    LOG.info("GlitchTip instrumentation initialized")
    return True
