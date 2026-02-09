# DECOMPOSITION — PROJ-2026-0209-jsonlint

**Source:** PL decomposition, consolidated by Caine for dispatch.

## Milestones

### M1: Core Implementation (python-cli-dev)
- Scaffold project (src-layout, pyproject.toml, Click>=8.0)
- Implement validate, format, minify subcommands
- Exit codes, UTF-8 enforcement, error format
- Unit tests (>=90% coverage)

### M2: QA + Commit (qa-engineer, scribe, git-commit-agent)
- QA validates all 7 success criteria
- Scribe logs decisions
- Git commit + tag v1.0.0

## Task Dispatch Order

| Task | Agent | Depends On | Type |
|------|-------|-----------|------|
| TASK_001 | python-cli-dev | None (root) | dev |
| TASK_002 | qa-engineer | TASK_001 | qa |
| TASK_003 | scribe | TASK_001 | scribe |
| TASK_004 | git-commit-agent | TASK_002 | commit |

## DCV Results
- Agent coverage: 5/5 ✓
- Scope coverage: 7/7 ✓
- Mandatory types: QA, Scribe, Commit ✓
- Dependency graph: complete, acyclic ✓
- Success criteria trace: 7/7 ✓
