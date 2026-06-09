#!/usr/bin/env python3
"""myscan — industrial-grade CLI skeleton."""

import sys
import click
from myscan.core import run_core

CONTEXT_SETTINGS = dict(help_option_names=["-h", "--help"])

@click.group(context_settings=CONTEXT_SETTINGS)
@click.version_option(package_name="myscan")
@click.option("-v", "--verbose", is_flag=True, help="Enable verbose output.")
@click.pass_context
def main(ctx: click.Context, verbose: bool) -> None:
    """myscan — does something useful."""
    ctx.ensure_object(dict)
    ctx.obj["verbose"] = verbose


@main.command()
@click.argument("target")
@click.option("--dry-run", is_flag=True, help="Simulate without writing.")
@click.pass_context
def process(ctx: click.Context, target: str, dry_run: bool) -> None:
    """Process TARGET file or directory."""
    if ctx.obj["verbose"]:
        click.echo(f"Processing: {target}")
    try:
        run_core(target, dry_run=dry_run)
    except FileNotFoundError as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()