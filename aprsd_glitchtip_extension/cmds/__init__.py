import click
from aprsd.cli_helper import AliasedGroup
from aprsd.main import cli


@cli.group(
    cls=AliasedGroup,
    aliases=["glitchtip"],
    help="APRSD extension for reporting errors and stack traces to GlitchTip",
)
@click.pass_context
def glitchtip(ctx):
    pass
