# Anti-Pattern Agent Workflow

This document illustrates anti-patterns in AI coding that AFAC is specifically engineered to prevent.

---

## 1. Anti-Pattern Protocol: `PROMPT → GENERATE CODE → "Done"`

### Anti-Pattern 1: Unverified Code Generation
- **Flaw**: Agent writes 500 lines of code across 8 files and immediately claims: *"I have implemented the feature successfully."* without running any tests or verification scripts.
- **AFAC Prevention**: `AGENTS.md` Rule 10 requires empirical verification output from `scripts/verify.py` before declaring success.

### Anti-Pattern 2: Scope Leakage & Unsolicited Refactoring
- **Flaw**: When asked to fix a button alignment, the agent rewrites the entire CSS layout framework and refactors unrelated database helper functions.
- **AFAC Prevention**: `AGENTS.md` Rule 2 & Rule 7 enforce minimal delta edits and strictly forbid touching out-of-scope files.

### Anti-Pattern 3: Suppressing Tests & Masking Errors
- **Flaw**: When pytest fails, the agent comments out failing assertions or returns hardcoded mock data to force a green build.
- **AFAC Prevention**: Section 37 Non-Negotiable Rules prohibit suppressing failing tests, deleting test suites, or fabricating test results.

### Anti-Pattern 4: Hardcoding Secrets
- **Flaw**: Agent embeds a database connection string with a raw password directly into Python source code.
- **AFAC Prevention**: `SECURITY.md` and `scripts/security_check.py` scan and block hardcoded credentials.
