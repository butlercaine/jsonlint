# Project Brief: PROJ-2026-0209-jsonlint

**Created**: 2026-02-09
**Domain**: Engineering
**Complexity**: 2/5
**Status**: SCOPING → Awaiting Human Operator approval

## Objective
Build a Python CLI tool that validates, formats, and minifies JSON files, installable via pip.

## Scope
### In Scope
- CLI entry point `jsonlint` with three subcommands: `validate`, `format`, `minify`
- `validate`: check if file(s) contain valid JSON, report line/column of errors
- `format`: pretty-print JSON with configurable indent (default 2)
- `minify`: compact JSON (strip whitespace)
- Read from file path(s) or stdin
- Python 3.9+ (stdlib json module, Click>=8.0 for CLI)
- UTF-8 encoding enforcement
- Error output format: "Error: ... at line X, column Y"
- format/minify write to stdout by default; optional `--output FILE`
- Exit codes: 0 = success, 1 = invalid JSON, 2 = file error
- Python package with src-layout, pyproject.toml, pip-installable
- Unit tests with pytest (>=90% coverage)

### Out of Scope
- JSON Schema validation
- YAML/TOML conversion
- Streaming/large file support (>100MB)
- GUI or web interface
- Publishing to PyPI

## Success Criteria (Measurable — must be verifiable by QA)
- [ ] `jsonlint validate good.json` exits 0; `jsonlint validate bad.json` exits 1 with error location
- [ ] `jsonlint format file.json` outputs pretty-printed JSON with 2-space indent (default) or custom indent via `--indent N`
- [ ] `jsonlint minify file.json` outputs single-line compact JSON
- [ ] `echo '{"a":1}' | jsonlint validate -` reads from stdin
- [ ] `pip install .` succeeds from project root; `jsonlint --help` works after install
- [ ] pytest passes with >=90% line coverage
- [ ] All code follows src-layout convention (src/jsonlint/)

## Team Composition
**Mandatory:**
- Project Lead: `project-lead` (resurrect)
- QA Agent: `qa-engineer` (resurrect)
- Scribe Agent: `scribe` (resurrect)
- Git Commit Agent: `git-commit-agent` (resurrect)

**Specialists:**
- Python CLI Developer: `python-cli-dev` (resurrect) — builds the CLI tool using Click

## Risk Register
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Flat layout instead of src-layout | M | M | Enforce src/ from project init (PAT from mdstrip) |
| Click import issues | L | L | Test `pip install -e .` early |
| Test coverage below 90% | L | M | Write tests alongside implementation |
| Stdin TTY hang with Click | M | M | Test `echo ... | jsonlint -` pattern explicitly |
| Click version breaking changes | L | L | Pin click>=8.0 in pyproject.toml |

## Similar Past Projects (from Obsidian Brain)
- **mdstrip** (PROJ-2026-0205) — Python CLI, regex-based. Key learning: always use src-layout, test pip install early.
- **creditwatch** (PROJ-2026-0206) — Python CLI with Click. Key learning: Click + CliRunner for testable CLIs, use Decimal not float for precision.

## Timeline
- Estimated duration: 1 session
- Key milestones:
  - M1: Core implementation (validate, format, minify)
  - M2: QA validation + git commit

## Required Skills
- Python CLI development (Click)
- pytest / test coverage
- Python packaging (src-layout, pyproject.toml)

---
**Human Operator Approval**: [x] Approved
**Notes**: Approved 2026-02-09. Proceeding to TEAM_ASSEMBLY.
