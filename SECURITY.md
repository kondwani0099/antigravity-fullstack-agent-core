# SECURITY.md — Mandatory Security Policy

Security is a primary, non-negotiable requirement for **Antigravity Full-Stack Agent Core (AFAC)** applications.

---

## 1. Non-Negotiable Security Rules

AI Agents and human contributors MUST strictly enforce the following security policies:

1. **Zero Secret Exposure**:
   - NEVER commit `.env` files, API keys, private tokens, passwords, or cloud credentials to Git.
   - All sensitive credentials MUST be loaded from environment variables via `pydantic-settings`.
   - Never output secret keys or tokens in logs, stdout, or error tracebacks.

2. **SQL Injection Prevention**:
   - ALL database operations MUST use parameterized queries via SQLAlchemy 2.0 ORM or explicit parameter binding.
   - Raw string concatenation or formatted SQL execution (`f"SELECT * FROM users WHERE name='{user_input}'"`) is STRICTLY FORBIDDEN.

3. **Input Validation & Sanitization**:
   - ALL incoming HTTP payloads MUST be validated through strict Pydantic v2 schemas on the backend.
   - Sanitize user-generated content to prevent Cross-Site Scripting (XSS).

4. **Authentication & Authorization**:
   - Passwords MUST be hashed using strong algorithms (`bcrypt` or `Argon2`). Plaintext password storage is FORBIDDEN.
   - Enforce authentication dependencies on all non-public API routers.
   - Apply Role-Based Access Control (RBAC) checks before performing data mutations.

5. **Safe Execution Controls**:
   - FORBIDDEN: Using `shell=True` in Python `subprocess`, or executing `eval()`, `exec()`, or dynamic code runners.
   - Validate and restrict uploaded file extensions, mime types, and file sizes.

6. **CORS & CSRF Safeguards**:
   - Explicitly configure Allowed Origins for Cross-Origin Resource Sharing (CORS). Avoid wildcard origins (`*`) in production.
   - Protect sensitive state-changing requests against CSRF.

---

## 2. Security Auditor Sub-Agent (`.agents/agents/security-auditor.md`)

Before completing any security-sensitive task (e.g. auth modifications, endpoint creation, file uploads, payment processing), the agent MUST invoke the **Security Auditor** sub-agent to audit changes.

### Risk Severity Matrix

| Severity | Description | Action Required |
| :--- | :--- | :--- |
| 🔴 **CRITICAL** | Hardcoded secrets, unauthenticated admin access, SQL injection, remote code execution. | **IMMEDIATE BLOCK**. Must be fixed before proceeding. |
| 🟠 **HIGH** | Missing CSRF/CORS restrictions, weak password hashing, unvalidated file uploads. | **BLOCK**. Requires immediate remediation. |
| 🟡 **MEDIUM** | Missing rate limiting, verbose internal error tracebacks, missing security headers. | Warning. Fix before production deployment. |
| 🟢 **LOW** | Minor configuration drift, missing docstrings on security handlers. | Informational. Address during routine maintenance. |
| ℹ️ **INFO** | General security best practice suggestions. | Optional enhancement. |

---

## 3. Automated Security Scanning (`scripts/security_check.py`)

Run automated static security analysis:

```bash
python scripts/security_check.py
```

The script scans for:
- Exposed secrets and private keys.
- Dangerous subprocess and `shell=True` calls.
- Unparameterized SQL query patterns.
- Open CORS configurations.

---

<div align="center">
  <sub>AFAC Security Policy — Zero Compromise Engineering</sub>
</div>
