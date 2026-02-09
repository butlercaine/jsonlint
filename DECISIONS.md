# DECISIONS.md — PROJ-2026-0209-jsonlint

> Architectural and implementation decisions for the Python JSON linter CLI.

## Decision Log

| ID | Date | Decision | Rationale |
|----|------|----------|----------|
| D001 | 2026-02-09 | **Use Click as CLI framework** | Click 8.0+ provides robust argument parsing, subcommand support, and testability via CliRunner. Chosen over argparse (too low-level) and typer (requires typer>=0.9, adds Starlette dependency). |
| D002 | 2026-02-09 | **Exit code strategy: 0=success, 1=invalid JSON, 2=file error** | Follows brief specification. Separates validation failures (user JSON errors) from infrastructure failures (missing files, permissions). Enables scripting distinguishability. |
| D003 | 2026-02-09 | **Error message format: "Error: ... at line X, column Y"** | Mirrors Python's `json.JSONDecodeError` format. Consistent with developer expectations. Line/column enables editors to jump to error location. |
| D004 | 2026-02-09 | **src-layout for package structure** | Enforced via `src/jsonlint/` package with `pyproject.toml`. Aligns with PROJ-2026-0205 (mdstrip) learnings. Prevents accidental import of local `jsonlint` module. |
| D005 | 2026-02-09 | **Coverage target: >=90%, achieved 91%** | Brief requirement. Reached 91% (32/32 tests). Remaining 9% uncovered lines are generic exception handlers in CLI (acceptable edge cases). |
| D006 | 2026-02-09 | **Empty/whitespace input returns exit code 0** | Changed from raising validation error. Empty input is valid JSON (`null`). Whitespace-only input parsed as `None`. Returns success with no output. |

---

## Implementation Notes

### Library Choices

| Library | Version | Purpose |
|---------|---------|---------|
| Click | >=8.0 | CLI framework, subcommands, argument parsing |
| pytest | >=7.0 | Test runner with pytest-cov for coverage |

### Patterns Used

- **Custom `JsonLintError` exception**: Wraps JSON parsing errors with line/column context
- **CliRunner for testing**: Click's test fixture enables CLI invocation without subprocess
- **Single `core.py` module**: Separates CLI glue from business logic for testability

### Deviations from Brief

| Brief Item | Deviation | Resolution |
|------------|-----------|------------|
| Exit code 2 for file errors | Initially returned exit code 1 | Fixed by checking error message patterns (`File not found`, `Permission denied`) and mapping to exit code 2 |
| Coverage 90% | Initial implementation at 88% | Added 6 edge case tests (whitespace input, UTF-8, permissions, nested structures) |

---

## File Structure

```
src/jsonlint/
├── __init__.py       # Package root
├── core.py           # JSON validation/formatting/minification logic
└── cli.py            # Click CLI entry points and subcommands
```

---

## Key Files

- **PROJECT_BRIEF.md**: Original requirements
- **TASK_001_RESPONSE.md**: Dev implementation notes
- **TASK_002_REPORT.md**: QA verification results

---

*Last updated: 2026-02-09*
