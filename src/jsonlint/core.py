"""Core JSON processing logic for jsonlint."""
import json
import sys
from pathlib import Path
from typing import Optional


class JsonLintError(Exception):
    """Custom exception for JSON linting errors with location info."""

    def __init__(self, message: str, lineno: int = None, colno: int = None):
        self.message = message
        self.lineno = lineno
        self.colno = colno
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format error message with location."""
        location = ""
        if self.lineno is not None:
            location = f" at line {self.lineno}"
            if self.colno is not None:
                location += f", column {self.colno}"
        return f"Error: {self.message}{location}"

    def to_dict(self) -> dict:
        """Convert error to dict for JSON serialization."""
        return {
            "error": self.message,
            "lineno": self.lineno,
            "colno": self.colno,
        }


def read_json_source(source: str) -> str:
    """Read JSON content from stdin, file path, or string.

    Args:
        source: '-' for stdin, file path, or raw JSON string

    Returns:
        JSON content as string
    """
    if source == "-":
        return sys.stdin.read()

    path = Path(source)
    if not path.exists():
        raise JsonLintError(f"File not found: {source}", lineno=None, colno=None)

    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        raise JsonLintError(f"Invalid UTF-8 encoding: {e}", lineno=None, colno=None)
    except PermissionError as e:
        raise JsonLintError(f"Permission denied: {source}", lineno=None, colno=None)


def parse_json(content: str) -> dict:
    """Parse JSON content and return parsed data.

    Args:
        content: JSON string content

    Returns:
        Parsed JSON data

    Raises:
        JsonLintError: With location info if parsing fails
    """
    # Handle empty or whitespace-only input
    if not content or not content.strip():
        return None

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise JsonLintError(
            e.msg,
            lineno=e.lineno,
            colno=e.colno if e.colno else None,
        )


def validate_json(source: str) -> dict:
    """Validate JSON from source and return parsed data.

    Args:
        source: '-' for stdin, file path, or raw JSON string

    Returns:
        Parsed JSON data
    """
    content = read_json_source(source)
    return parse_json(content)


def format_json(
    data,
    indent: int = 2,
    output_file: Optional[str] = None,
) -> Optional[str]:
    """Format JSON with specified indentation.

    Args:
        data: Parsed JSON data
        indent: Number of spaces for indentation (default 2)
        output_file: Optional file path to write output

    Returns:
        Formatted JSON string if output_file is None, else None
    """
    result = json.dumps(data, indent=indent, ensure_ascii=False)

    if output_file:
        path = Path(output_file)
        path.write_text(result + "\n", encoding="utf-8")
        return None

    return result


def minify_json(data, output_file: Optional[str] = None) -> Optional[str]:
    """Minify JSON to single line.

    Args:
        data: Parsed JSON data
        output_file: Optional file path to write output

    Returns:
        Minified JSON string if output_file is None, else None
    """
    result = json.dumps(data, separators=(",", ":"), ensure_ascii=False)

    if output_file:
        path = Path(output_file)
        path.write_text(result + "\n", encoding="utf-8")
        return None

    return result
