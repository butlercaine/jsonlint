"""CLI entry point for jsonlint using Click."""
import sys
from typing import Optional

import click

from jsonlint.core import (
    JsonLintError,
    format_json,
    minify_json,
    validate_json,
)


def exit_with_code(code: int) -> int:
    """Exit with given code."""
    sys.exit(code)


@click.group()
def main():
    """JSON linter, formatter, and minifier."""
    pass


@main.command(name="validate")
@click.argument(
    "source",
    type=str,
    default="-",
)
def validate(source: str):
    """Validate JSON from file or stdin.

    SOURCE can be a file path or '-' for stdin.

    Exit codes:
        0 - Valid JSON
        1 - Invalid JSON
        2 - File/IO error
    """
    try:
        data = validate_json(source)
        if data is not None:
            click.echo("Valid JSON")
        else:
            click.echo("Valid JSON")
    except JsonLintError as e:
        # Check if it's a file error (exit code 2)
        if "not found" in e.message.lower() or "permission denied" in e.message.lower():
            click.echo(str(e), err=True)
            exit_with_code(2)
        click.echo(str(e), err=True)
        exit_with_code(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        exit_with_code(2)


@main.command(name="format")
@click.argument(
    "source",
    type=str,
    default="-",
)
@click.option(
    "--indent",
    "-i",
    type=int,
    default=2,
    help="Number of spaces for indentation (default: 2)",
)
@click.option(
    "--output",
    "-o",
    type=str,
    default=None,
    help="Output file path (default: stdout)",
)
def format_cmd(source: str, indent: int, output: Optional[str]):
    """Format JSON from file or stdin with indentation.

    SOURCE can be a file path or '-' for stdin.

    Exit codes:
        0 - Success
        1 - Invalid JSON
        2 - File/IO error
    """
    try:
        data = validate_json(source)
        result = format_json(data, indent=indent, output_file=output)

        if result:
            click.echo(result)

    except JsonLintError as e:
        click.echo(str(e), err=True)
        exit_with_code(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        exit_with_code(2)


@main.command(name="minify")
@click.argument(
    "source",
    type=str,
    default="-",
)
@click.option(
    "--output",
    "-o",
    type=str,
    default=None,
    help="Output file path (default: stdout)",
)
def minify_cmd(source: str, output: Optional[str]):
    """Minify JSON from file or stdin to single line.

    SOURCE can be a file path or '-' for stdin.

    Exit codes:
        0 - Success
        1 - Invalid JSON
        2 - File/IO error
    """
    try:
        data = validate_json(source)
        result = minify_json(data, output_file=output)

        if result:
            click.echo(result)

    except JsonLintError as e:
        click.echo(str(e), err=True)
        exit_with_code(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        exit_with_code(2)


if __name__ == "__main__":
    main()
