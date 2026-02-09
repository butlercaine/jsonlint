"""Tests for jsonlint CLI using Click CliRunner."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from jsonlint.cli import main


@pytest.fixture
def runner():
    """Create a Click CLI runner."""
    return CliRunner()


@pytest.fixture
def valid_json_file(tmp_path):
    """Create a valid JSON file."""
    data = {"key": "value", "number": 42, "nested": {"a": 1, "b": 2}}
    path = tmp_path / "valid.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return str(path)


@pytest.fixture
def invalid_json_file(tmp_path):
    """Create an invalid JSON file."""
    path = tmp_path / "invalid.json"
    path.write_text('{"key": "value", "incomplete"', encoding="utf-8")
    return str(path)


class TestValidateCommand:
    """Tests for jsonlint validate command."""

    def test_validate_valid_json_stdin(self, runner):
        """Test validating valid JSON from stdin."""
        result = runner.invoke(main, ["validate"], input='{"key": "value"}')
        assert result.exit_code == 0
        assert "Valid JSON" in result.output

    def test_validate_valid_json_file(self, runner, valid_json_file):
        """Test validating valid JSON from file."""
        result = runner.invoke(main, ["validate", valid_json_file])
        assert result.exit_code == 0
        assert "Valid JSON" in result.output

    def test_validate_invalid_json_stdin(self, runner):
        """Test validating invalid JSON from stdin."""
        result = runner.invoke(main, ["validate"], input='{"key": "value"')
        assert result.exit_code == 1
        assert "Error:" in result.output
        assert "line" in result.output.lower()

    def test_validate_invalid_json_file(self, runner, invalid_json_file):
        """Test validating invalid JSON from file."""
        result = runner.invoke(main, ["validate", invalid_json_file])
        assert result.exit_code == 1
        assert "Error:" in result.output

    def test_validate_file_not_found(self, runner):
        """Test validating non-existent file."""
        result = runner.invoke(main, ["validate", "/nonexistent/file.json"])
        assert result.exit_code == 2
        assert "Error:" in result.output
        assert "not found" in result.output.lower()

    def test_validate_empty_stdin(self, runner):
        """Test validating empty stdin."""
        result = runner.invoke(main, ["validate"], input="")
        assert result.exit_code == 0

    def test_validate_utf8_content(self, runner):
        """Test validating UTF-8 characters."""
        result = runner.invoke(
            main, ["validate"], input='{"emoji": "😀", "chinese": "中文"}'
        )
        assert result.exit_code == 0


class TestFormatCommand:
    """Tests for jsonlint format command."""

    def test_format_default_indent(self, runner):
        """Test formatting with default 2-space indent."""
        result = runner.invoke(main, ["format"], input='{"key":"value","num":1}')
        assert result.exit_code == 0
        lines = result.output.strip().split("\n")
        # Should have multiple lines with 2-space indentation
        assert len(lines) >= 2
        assert "  " in lines[1]  # 2-space indent

    def test_format_custom_indent_4(self, runner):
        """Test formatting with 4-space indent."""
        result = runner.invoke(main, ["format", "--indent", "4"], input='{"a":1}')
        assert result.exit_code == 0
        lines = result.output.strip().split("\n")
        assert "    " in lines[1]  # 4-space indent

    def test_format_output_file(self, runner, tmp_path):
        """Test formatting to output file."""
        output_file = tmp_path / "output.json"
        result = runner.invoke(
            main, ["format", "-o", str(output_file)], input='{"a":1}'
        )
        assert result.exit_code == 0
        content = output_file.read_text(encoding="utf-8")
        data = json.loads(content)
        assert data == {"a": 1}

    def test_format_invalid_json(self, runner):
        """Test formatting invalid JSON."""
        result = runner.invoke(main, ["format"], input='{"invalid":')
        assert result.exit_code == 1
        assert "Error:" in result.output

    def test_format_stdin_dash(self, runner):
        """Test formatting with stdin dash."""
        result = runner.invoke(main, ["format", "-"], input='{"test":123}')
        assert result.exit_code == 0


class TestMinifyCommand:
    """Tests for jsonlint minify command."""

    def test_minify_single_line(self, runner):
        """Test minification produces single line."""
        result = runner.invoke(main, ["minify"], input='{"a": 1, "b": 2}')
        assert result.exit_code == 0
        assert "\n" not in result.output.strip()
        assert result.output.strip() == '{"a":1,"b":2}'

    def test_minify_output_file(self, runner, tmp_path):
        """Test minification to output file."""
        output_file = tmp_path / "minified.json"
        result = runner.invoke(
            main, ["minify", "-o", str(output_file)], input='{"a":1}'
        )
        assert result.exit_code == 0
        content = output_file.read_text(encoding="utf-8")
        assert content.strip() == '{"a":1}'

    def test_minify_invalid_json(self, runner):
        """Test minifying invalid JSON."""
        result = runner.invoke(main, ["minify"], input='{"broken":')
        assert result.exit_code == 1
        assert "Error:" in result.output

    def test_minify_nested_json(self, runner):
        """Test minifying nested JSON."""
        data = {"outer": {"inner": {"deep": "value"}}}
        result = runner.invoke(main, ["minify"], input=json.dumps(data))
        assert result.exit_code == 0
        assert result.output.strip() == '{"outer":{"inner":{"deep":"value"}}}'


class TestHelpCommand:
    """Tests for help and CLI structure."""

    def test_help_shows_subcommands(self, runner):
        """Test that --help shows all subcommands."""
        result = runner.invoke(main, ["--help"])
        assert result.exit_code == 0
        assert "validate" in result.output
        assert "format" in result.output
        assert "minify" in result.output

    def test_validate_help(self, runner):
        """Test validate subcommand help."""
        result = runner.invoke(main, ["validate", "--help"])
        assert result.exit_code == 0
        assert "Validate JSON" in result.output

    def test_format_help(self, runner):
        """Test format subcommand help."""
        result = runner.invoke(main, ["format", "--help"])
        assert result.exit_code == 0
        assert "--indent" in result.output
        assert "--output" in result.output

    def test_minify_help(self, runner):
        """Test minify subcommand help."""
        result = runner.invoke(main, ["minify", "--help"])
        assert result.exit_code == 0
        assert "--output" in result.output


class TestEdgeCases:
    """Test edge cases."""

    def test_whitespace_only_input(self, runner):
        """Test whitespace-only input."""
        result = runner.invoke(main, ["validate"], input="   \n\t  ")
        assert result.exit_code == 0

    def test_array_json(self, runner):
        """Test JSON array handling."""
        result = runner.invoke(main, ["format"], input='[1, 2, 3, "four"]')
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert data == [1, 2, 3, "four"]

    def test_null_json(self, runner):
        """Test null JSON value."""
        result = runner.invoke(main, ["format"], input="null")
        assert result.exit_code == 0
        assert result.output.strip() == "null"

    def test_boolean_json(self, runner):
        """Test boolean JSON values."""
        result = runner.invoke(main, ["format"], input="true")
        assert result.exit_code == 0
        assert result.output.strip() == "true"

    def test_number_json(self, runner):
        """Test number JSON values."""
        result = runner.invoke(main, ["format"], input="42.5")
        assert result.exit_code == 0
        assert result.output.strip() == "42.5"

    def test_utf8_file_roundtrip(self, runner, tmp_path):
        """Test UTF-8 encoding roundtrip."""
        data = {"emoji": "😀", "chinese": "中文", "arabic": "مرحبا"}
        input_file = tmp_path / "utf8.json"
        input_file.write_text(json.dumps(data), encoding="utf-8")

        result = runner.invoke(main, ["format", str(input_file)])
        assert result.exit_code == 0
        output_data = json.loads(result.output)
        assert output_data == data

    def test_permission_denied(self, runner, tmp_path):
        """Test permission denied error."""
        # Create a file and remove read permission
        protected_file = tmp_path / "protected.json"
        protected_file.write_text('{"key": "value"}', encoding="utf-8")
        protected_file.chmod(0o000)

        result = runner.invoke(main, ["validate", str(protected_file)])
        assert result.exit_code == 2
        assert "Error:" in result.output
        assert "permission" in result.output.lower()

        # Restore permission for cleanup
        protected_file.chmod(0o644)

    def test_invalid_encoding_file(self, runner, tmp_path):
        """Test invalid UTF-8 encoding file."""
        invalid_file = tmp_path / "invalid_utf8.json"
        invalid_file.write_bytes(b'\x80\x81\x82')  # Invalid UTF-8 bytes

        result = runner.invoke(main, ["validate", str(invalid_file)])
        # Encoding error is raised as JsonLintError (exit code 1)
        assert result.exit_code == 1
        assert "Error:" in result.output

    def test_format_to_stdout_vs_file(self, runner, tmp_path):
        """Test that format outputs to stdout by default."""
        result = runner.invoke(main, ["format"], input='{"a":1}')
        assert result.exit_code == 0
        # Should have formatted output with newlines
        assert '"a": 1' in result.output
        assert '\n' in result.output

        # With output file, stdout should have less content
        output_file = tmp_path / "out.json"
        result = runner.invoke(main, ["format", "-o", str(output_file)], input='{"a":1}')
        assert result.exit_code == 0
        # When outputting to file, check file has content
        assert output_file.read_text(encoding="utf-8") == '{\n  "a": 1\n}\n'

    def test_minify_to_stdout_vs_file(self, runner, tmp_path):
        """Test that minify outputs to stdout by default."""
        result = runner.invoke(main, ["minify"], input='{"a":1}')
        assert result.exit_code == 0
        assert '{"a":1}' in result.output

        # With output file, stdout should be empty
        output_file = tmp_path / "out.json"
        result = runner.invoke(main, ["minify", "-o", str(output_file)], input='{"a":1}')
        assert result.exit_code == 0
        assert result.output == ""

    def test_unicode_output_preserved(self, runner):
        """Test that Unicode is preserved in output."""
        result = runner.invoke(main, ["format"], input='{"emoji": "😀"}')
        assert result.exit_code == 0
        assert "😀" in result.output

    def test_nested_structure_format(self, runner):
        """Test formatting deeply nested structures."""
        data = {
            "level1": {
                "level2": {
                    "level3": {
                        "level4": ["a", "b", "c"]
                    }
                }
            }
        }
        result = runner.invoke(main, ["format"], input=json.dumps(data))
        assert result.exit_code == 0
        # Check indentation is consistent
        lines = result.output.split("\n")
        assert any("    " in line for line in lines)  # 4 spaces for level2+

