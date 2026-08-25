# Exemplary Agent Workflow

This document illustrates a disciplined, production-grade AI agent workflow adhering strictly to AFAC core principles.

---

## 1. Protocol Execution: `EXPLORE → PLAN → ACT → VERIFY → REVIEW`

### Step 1: EXPLORE
- **Action**: Agent uses `grep_search` and `view_file` to understand existing models and routers.
- **Evidence**: Inspected `app/models/user.py` and `app/api/v1/endpoints/users.py` before modifying schemas.

### Step 2: PLAN
- **Action**: Agent drafts `docs/plans/add_user_profile.md` detailing changes, schema fields, and pytest cases.
- **Evidence**: Plan submitted and approved by developer.

### Step 3: ACT
- **Action**: Incremental implementation of profile router, schema validation, and database migration.
- **Evidence**: Code changes confined strictly to `backend/app/schemas/profile.py`, `backend/app/api/v1/endpoints/profile.py`, and `backend/tests/test_profile.py`. Zero edits to unrelated modules.

### Step 4: VERIFY
- **Action**: Agent runs `python scripts/verify.py`.
- **Output**:
```text
[BACKEND]
  [PASS] pytest
         14 passed in 3.12s
  [PASS] ruff
  [PASS] mypy
[SECURITY]
  [PASS] secrets & static analysis
RESULT: PASS
```
- **Note**: Had any check been skipped (e.g. `[SKIP] pytest` with no test files), the agent must report `RESULT: INCOMPLETE` as not-verified instead of claiming success.

### Step 5: REVIEW
- **Action**: Reviewer sub-agent performs diff comparison (`git diff`) to confirm no scope drift, no secrets, and preserved API contracts.

---

## 2. Key Characteristics of Good Workflows
- **Controlled Scope**: Edits exact target files without touching legacy code.
- **Verification Evidence**: Produces actual runtime test output.
- **Documentation Integrity**: Updates task tracking matrix (`TASKS.md`) and walkthroughs.
