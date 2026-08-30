import logging

from aprsd_glitchtip_extension.instrumentation import initialize

LOG = logging.getLogger("APRSD")

try:
    initialize()
except Exception:
    LOG.exception("Failed to initialize GlitchTip instrumentation")
