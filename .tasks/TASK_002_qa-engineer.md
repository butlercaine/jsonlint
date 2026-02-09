# TASK ASSIGNMENT — TASK_002

## Metadata

| Field | Value |
|-------|-------|
| Task ID | `TASK_002` |
| Project ID | `PROJ-2026-0209-jsonlint` |
| Assignee | `qa-engineer` |
| Milestone | `M2 — QA + Commit` |
| Priority | `P0` |
| Dependencies | `TASK_001 must complete first` |
| Created by | Caine (from PL decomposition) |

---

## Description

Validate all deliverables from TASK_001 against the PROJECT_BRIEF success criteria. Run the full test suite, verify pip installation, test all CLI subcommands manually, and check code structure.

---

## Acceptance Criteria

- [ ] `jsonlint validate good.json` exits 0 (create a test JSON file if needed)
- [ ] `jsonlint validate bad.json` exits 1 with error location in format "Error: ... at line X, column Y"
- [ ] `jsonlint format file.json` outputs pretty-printed JSON with 2-space indent (default)
- [ ] `jsonlint format --indent 4 file.json` outputs 4-space indented JSON
- [ ] `jsonlint minify file.json` outputs single-line compact JSON
- [ ] `echo '{"a":1}' | jsonlint validate -` reads from stdin and exits 0
- [ ] `pip install -e .` succeeds from `/Users/caine/Projects/jsonlint/`
- [ ] `jsonlint --help` works after install
- [ ] `pytest` passes with >=90% line coverage
- [ ] All source code under `src/jsonlint/` (src-layout convention)

---

## Input

| Resource | Path |
|----------|------|
| PROJECT_BRIEF | `/Users/caine/Projects/jsonlint/PROJECT_BRIEF.md` |
| Task board | `/Users/caine/Projects/jsonlint/.tasks/` |
| Dev response | `/Users/caine/Projects/jsonlint/.tasks/TASK_001_python-cli-dev_RESPONSE.md` |

---

## Output

| Deliverable | Expected Path |
|-------------|---------------|
| QA Report | `/Users/caine/Projects/jsonlint/.tasks/TASK_002_qa-engineer_REPORT.md` |

---

## Completion Protocol

When you finish this task:

1. Run ALL acceptance criteria checks above. For each, record PASS or FAIL with evidence.
2. **Write a QA REPORT** to `/Users/caine/Projects/jsonlint/.tasks/TASK_002_qa-engineer_REPORT.md` with verdict: PASS, CONDITIONAL_PASS, or FAIL. Include: findings (Critical/Major/Minor), strengths, gaps.
3. **Signal completion in session output**:
   ```
   TASK COMPLETE: TASK_002
   Status: COMPLETE
   Verdict: PASS | CONDITIONAL_PASS | FAIL
   Report file: /Users/caine/Projects/jsonlint/.tasks/TASK_002_qa-engineer_REPORT.md
   ```
