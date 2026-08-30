APRSD GlitchTip Extension
==========================

[![PyPI](https://img.shields.io/pypi/v/aprsd-glitchtip-extension.svg)](https://pypi.org/project/aprsd-glitchtip-extension/)
[![Python Version](https://img.shields.io/pypi/pyversions/aprsd-glitchtip-extension)](https://pypi.org/project/aprsd-glitchtip-extension)
[![License](https://img.shields.io/pypi/l/aprsd-glitchtip-extension)](https://opensource.org/licenses/Apache Software License 2.0)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)

APRSD extension that initializes the Sentry Python SDK for GlitchTip error
reporting. The extension loads through APRSD's `aprsd.extension` entry-point
group and does not require APRSD as a Python package dependency; the APRSD
runtime provides APRSD itself.

Features
--------

- Initializes the Sentry SDK when APRSD imports the extension entry point.
- Sends APRSD `ERROR` and `EXCEPTION` log records to GlitchTip.
- Captures uncaught main-thread and background-thread exceptions.
- Supports deployment environment, release, and trace sampling metadata.
- Does not prevent APRSD from starting when no DSN is configured.

Requirements
------------

- APRSD 4.0 or newer in the runtime environment.
- Python 3.11 or newer.
- A GlitchTip project DSN.

Installation
------------

For a normal APRSD installation, install the extension into the same Python
environment as APRSD:

```console
pip install aprsd-glitchtip-extension
```

The container deployment can install the package directly from the GitHub
mirror through `APRSD_EXTENSIONS`:

```yaml
environment:
  APRSD_EXTENSIONS: >-
    git+https://github.com/hemna/aprsd-irc-extension.git,
    git+https://github.com/hemna/aprsd-glitchtip-extension.git
```

Configuration
-------------

Configure the DSN before starting APRSD. The extension accepts
`APRSD_GLITCHTIP_DSN`, `GLITCHTIP_DSN`, and `SENTRY_DSN`, in that order:

```console
export APRSD_GLITCHTIP_DSN='https://public-key@glitchtip.example/7'
export APRSD_GLITCHTIP_ENABLED=true
export SENTRY_ENVIRONMENT=production
export SENTRY_RELEASE='aprsd@5.0.0'
export APRSD_GLITCHTIP_TRACES_SAMPLE_RATE=0.01
```

Supported environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `APRSD_GLITCHTIP_ENABLED` | `true` | Enable or disable initialization |
| `APRSD_GLITCHTIP_DSN` | unset | Preferred GlitchTip/Sentry DSN |
| `GLITCHTIP_DSN` | unset | DSN fallback |
| `SENTRY_DSN` | unset | Sentry-compatible DSN fallback |
| `SENTRY_ENVIRONMENT` | unset | Environment attached to events |
| `SENTRY_RELEASE` | unset | Release attached to events |
| `APRSD_GLITCHTIP_TRACES_SAMPLE_RATE` | `0.01` | Transaction trace sampling fraction |

If no DSN is configured, the extension logs `GlitchTip DSN is not configured`
and returns without initializing the SDK. This permits APRSD to run without
GlitchTip reporting.

Oslo configuration
------------------

The extension also exports the `aprsd_glitchtip_extension` oslo.config group
for APRSD configuration discovery:

- `enabled`: Boolean, default `true`.
- `dsn`: Secret string option, default unset.
- `environment`: String, default `production`.
- `traces_sample_rate`: Float from `0.0` to `1.0`, default `0.01`.

The current initialization path reads environment variables. The oslo.config
options are exported for configuration discovery and future APRSD configuration
integration.

Verification
------------

Run the project checks with uv:

```console
uv sync --extra dev
uv run pytest -q
uv run ruff check aprsd_glitchtip_extension tests
uv run ruff format --check aprsd_glitchtip_extension tests
uv build
```

Development
-----------

Changes are developed on branches and submitted through pull requests to the
public GitHub repository:

https://github.com/hemna/aprsd-glitchtip-extension

License
-------

Distributed under the terms of the Apache Software License 2.0.
