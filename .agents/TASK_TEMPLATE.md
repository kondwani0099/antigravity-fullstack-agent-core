# AFAC v2.0.0 Task Template Contracts

## Active Plan

**Goal:** Provide the minimal context to satisfy the ticket.
**Files:**
- [ ] `path/to/file`

**Steps:**
1. [ ] Do X to Y
2. [ ] Verify Z

**Constraints:**
- Preserve behavior X.
- Ensure Y matches the contract.

**Risks:**
- Potential breaking change in Z.

**Verification:**
- `python scripts/verify.py` — confirm NO `[SKIP]` on test checks; `RESULT: INCOMPLETE` is NOT a pass.
- `pytest` — include at least one failure-case (negative) test per endpoint (bad input, not found, unauthorized) alongside happy path.
- `npm run test`
