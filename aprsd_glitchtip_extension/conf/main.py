from oslo_config import cfg

extension_group = cfg.OptGroup(
    name="aprsd_glitchtip_extension",
    title="APRSD glitchtip extension settings",
)

extension_opts = [
    cfg.BoolOpt(
        "enabled",
        default=True,
        help="Enable the extension?",
    ),
    cfg.StrOpt(
        "dsn",
        default=None,
        secret=True,
        help="GlitchTip/Sentry DSN. APRSD_GLITCHTIP_DSN is also supported.",
    ),
    cfg.StrOpt(
        "environment",
        default="production",
        help="Deployment environment attached to GlitchTip events.",
    ),
    cfg.FloatOpt(
        "traces_sample_rate",
        default=0.01,
        min=0.0,
        max=1.0,
        help="Fraction of transactions to trace.",
    ),
]

ALL_OPTS = extension_opts


def register_opts(cfg):
    cfg.register_group(extension_group)
    cfg.register_opts(ALL_OPTS, group=extension_group)


def list_opts():
    return {
        extension_group.name: extension_opts,
    }
