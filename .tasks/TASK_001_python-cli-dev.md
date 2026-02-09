# TASK ASSIGNMENT — TASK_001

## Metadata

| Field | Value |
|-------|-------|
| Task ID | `TASK_001` |
| Project ID | `PROJ-2026-0209-jsonlint` |
| Assignee | `python-cli-dev` |
| Milestone | `M1 — Core Implementation` |
| Priority | `P0` (blocker — all other tasks depend on this) |
| Dependencies | `None` (root task) |
| Created by | Caine (from PL decomposition) |

---

## Description

Build a complete Python CLI tool `jsonlint` that validates, formats, and minifies JSON files. This is the full M1 implementation — scaffold through tests.

**Project scaffold:**
- src-layout: `src/jsonlint/` with `__init__.py`, `cli.py`, `core.py`
- `pyproject.toml` with Click>=8.0, Python>=3.9, `[project.scripts] jsonlint = "jsonlint.cli:main"`
- `tests/` directory with pytest

**CLI structure (Click):**
- `jsonlint validate <file|->` — validate JSON, report errors with "Error: ... at line X, column Y" format
- `jsonlint format <file|->` — pretty-print with `--indent N` (default 2), `--output FILE` optional
- `jsonlint minify <file|->` — compact single-line output, `--output FILE` optional
- `-` means read from stdin

**Requirements:**
- stdlib `json` module only (no orjson)
- UTF-8 encoding enforcement on all file I/O
- Exit codes: 0 = success, 1 = invalid JSON, 2 = file error
- All output to stdout by default

**Tests (pytest + Click CliRunner):**
- Valid JSON → exit 0
- Invalid JSON → exit 1 + error location in output
- Format with default indent (2) and custom indent (4)
- Minify produces single-line output
- Stdin reading works
- `--output FILE` writes to file
- File not found → exit 2
- Coverage >= 90%

---

## Acceptance Criteria

- [ ] `pip install -e .` succeeds from project root
- [ ] `jsonlint --help` shows validate/format/minify subcommands
- [ ] `jsonlint validate good.json` exits 0
- [ ] `jsonlint validate bad.json` exits 1 with "Error: ... at line X, column Y"
- [ ] `jsonlint format file.json` outputs 2-space indented JSON
- [ ] `jsonlint format --indent 4 file.json` outputs 4-space indented JSON
- [ ] `jsonlint minify file.json` outputs single-line JSON
- [ ] `echo '{"a":1}' | jsonlint validate -` reads from stdin and exits 0
- [ ] `pytest` passes with >=90% line coverage
- [ ] All code under `src/jsonlint/` (src-layout)

---

## Input

| Resource | Path |
|----------|------|
| PROJECT_BRIEF | `/Users/caine/Projects/jsonlint/PROJECT_BRIEF.md` |
| Task board | `/Users/caine/Projects/jsonlint/.tasks/` |

---

## Output

| Deliverable | Expected Path |
|-------------|---------------|
| Package source | `/Users/caine/Projects/jsonlint/src/jsonlint/` |
| CLI entry point | `/Users/caine/Projects/jsonlint/src/jsonlint/cli.py` |
| Core logic | `/Users/caine/Projects/jsonlint/src/jsonlint/core.py` |
| pyproject.toml | `/Users/caine/Projects/jsonlint/pyproject.toml` |
| Tests | `/Users/caine/Projects/jsonlint/tests/` |

---

## Completion Protocol

When you finish this task:

0. **Verify deliverables** before writing anything:
   - Run `pip install -e .` and confirm it succeeds.
   - Run `jsonlint --help` and confirm it shows subcommands.
   - Run `pytest tests/ -v --cov=jsonlint --cov-report=term-missing` and confirm all tests pass with >=90% coverage.
   - Do NOT mark COMPLETE if any of these fail.
1. **Write deliverables** to the output paths listed above.
2. **Write a TASK_RESPONSE file** to `/Users/caine/Projects/jsonlint/.tasks/TASK_001_python-cli-dev_RESPONSE.md`. Include: status, summary, deliverables list, issues encountered, acceptance criteria self-check.
3. **Signal completion in session output** — your final message must include:
   ```
   TASK COMPLETE: TASK_001
   Status: COMPLETE | BLOCKED | FAILED
   Response file: /Users/caine/Projects/jsonlint/.tasks/TASK_001_python-cli-dev_RESPONSE.md
   ```
