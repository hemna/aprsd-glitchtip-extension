APRSD GlitchTip Extension
=========================

[![PyPI](https://img.shields.io/pypi/v/aprsd-glitchtip-extension.svg)](https://pypi.org/project/aprsd-glitchtip-extension/)
[![Status](https://img.shields.io/pypi/status/aprsd-glitchtip-extension.svg)](https://pypi.org/project/aprsd-glitchtip-extension/)
[![Python Version](https://img.shields.io/pypi/pyversions/aprsd-glitchtip-extension)](https://pypi.org/project/aprsd-glitchtip-extension)
[![License](https://img.shields.io/pypi/l/aprsd-glitchtip-extension)](https://opensource.org/licenses/Apache Software License 2.0)

[![Read the documentation at https://aprsd-glitchtip-extension.readthedocs.io/](https://img.shields.io/readthedocs/aprsd-glitchtip-extension/latest.svg?label=Read%20the%20Docs)](https://aprsd-glitchtip-extension.readthedocs.io/)
[![Tests](https://github.com/hemna/aprsd-glitchtip-extension/workflows/Tests/badge.svg)](https://github.com/hemna/aprsd-glitchtip-extension/actions?workflow=Tests)
[![Codecov](https://codecov.io/gh/hemna/aprsd-glitchtip-extension/branch/main/graph/badge.svg)](https://codecov.io/gh/hemna/aprsd-glitchtip-extension)

[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)

---

> [!WARNING]
> Legal operation of this software requires an amateur radio license and a valid call sign.

> [!NOTE]
> Star this repo to follow our progress! This code is under active development, and contributions are both welcomed and appreciated. See [CONTRIBUTING.md](<https://github.com/craigerl/aprsd/blob/master/CONTRIBUTING.md>) for details.

# Features

- Initializes the Sentry SDK when APRSD imports the extension entry point.
- Sends APRSD `ERROR` and `EXCEPTION` log records to GlitchTip.
- Captures uncaught main-thread and background-thread exceptions.
- Supports deployment environment and release metadata.

# Requirements

- APRSD 4.0 or newer.
- A GlitchTip project DSN.

# Configuration

Install the extension into the same environment as APRSD, then enable the
`glitchtip` entry point by installing the package. Configure the DSN through an
environment variable before starting APRSD:

```shell
export APRSD_GLITCHTIP_DSN='https://public-key@glitchtip.example/7'
export APRSD_GLITCHTIP_ENABLED=true
export SENTRY_ENVIRONMENT=production
export SENTRY_RELEASE='aprsd@4.2.4'
export APRSD_GLITCHTIP_TRACES_SAMPLE_RATE=0.01
```

`GLITCHTIP_DSN` and `SENTRY_DSN` are accepted as DSN fallbacks. If no DSN is
configured, the extension logs that instrumentation is disabled and APRSD
continues starting.

# Installation

You can install *APRSD GlitchTip Extension* via
[pip](https://pip.pypa.io/) from [PyPI](https://pypi.org/):

``` console
$ pip install aprsd-glitchtip-extension
```

# Usage

Please see the [Command-line Reference](https://aprsd-glitchtip-extension.readthedocs.io/en/latest/usage.html)
for details.

# Contributing

Contributions are very welcome. To learn more, see the [Contributor
Guide](CONTRIBUTING.rst).

# License

Distributed under the terms of the
[Apache Software License 2.0 license](https://opensource.org/licenses/Apache Software License 2.0), *APRSD GlitchTip Extension* is free and open source software.

# Issues

If you encounter any problems, please [file an issue](https://github.com/hemna/aprsd-glitchtip-extension/issues)
along with a detailed description.

# Credits

This project was generated from [@hemna](https://github.com/hemna)\'s
[APRSD Extension Python Cookiecutter]() template.
