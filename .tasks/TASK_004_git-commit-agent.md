# TASK ASSIGNMENT — TASK_004

## Metadata

| Field | Value |
|-------|-------|
| Task ID | `TASK_004` |
| Project ID | `PROJ-2026-0209-jsonlint` |
| Assignee | `git-commit-agent` |
| Milestone | `M2 — QA + Commit` |
| Priority | `P1` |
| Dependencies | `TASK_002 must complete with PASS verdict` |
| Created by | Caine (from PL decomposition) |

---

## Description

Initialize a git repository for the jsonlint project, commit all source code, and push to GitHub at `butlercaine/jsonlint`. Tag the release as v1.0.0.

---

## Acceptance Criteria

- [ ] Git repo initialized at `/Users/caine/Projects/jsonlint/`
- [ ] All source files committed (src/, tests/, pyproject.toml, DECISIONS.md, PROJECT_BRIEF.md)
- [ ] .gitignore includes: __pycache__, *.egg-info, .eggs, dist/, build/, .pytest_cache, .coverage, *.pyc
- [ ] Commit message follows conventional format: `feat(jsonlint): validate, format, and minify JSON files`
- [ ] Pushed to `butlercaine/jsonlint` on GitHub
- [ ] Tagged as `v1.0.0`

---

## Input

| Resource | Path |
|----------|------|
| Project root | `/Users/caine/Projects/jsonlint/` |
| QA Report | `/Users/caine/Projects/jsonlint/.tasks/TASK_002_qa-engineer_REPORT.md` |

---

## Output

| Deliverable | Expected Path |
|-------------|---------------|
| Git repository | `/Users/caine/Projects/jsonlint/.git/` |
| GitHub remote | `https://github.com/butlercaine/jsonlint` |

---

## Completion Protocol

When you finish this task:

1. Verify the repo is pushed and tagged on GitHub.
2. **Write a TASK_RESPONSE file** to `/Users/caine/Projects/jsonlint/.tasks/TASK_004_git-commit-agent_RESPONSE.md`.
3. **Signal completion in session output**:
   ```
   TASK COMPLETE: TASK_004
   Status: COMPLETE
   Response file: /Users/caine/Projects/jsonlint/.tasks/TASK_004_git-commit-agent_RESPONSE.md
   ```
