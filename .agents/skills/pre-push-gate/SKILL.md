---
name: pre-push-gate
description: Mandatory pre-push and pre-CI/CD gate running structural validation, security checks, and testing scripts before any code is pushed to remote.
---

# Pre-Push & Pre-CI/CD Gate Skill Directive

<PRE_PUSH_GATE>
1. **Run Before Every Push**: Never run `git push` or open a PR/MR for CI/CD without first executing `python scripts/pre_push.py` (which runs structural validation, static security checks, and `scripts/verify.py`).
2. **Security Checks First**: Execute `python scripts/security_check.py` (and applicable stack scanners such as `gosec`, `govulncheck`, `bandit`, `pip-audit`, `npm audit`, or `security-audit` diff review). Block the push immediately on any secret leak, unsafe shell/eval call, or `CRITICAL`/`HIGH` vulnerability.
3. **Testing & Static Analysis Gate**: Execute all applicable test suites and linters (`pytest`, `ruff`, `mypy`, `go vet ./...`, `go test -race ./...`, `golangci-lint run`, `npm run lint`, `npm run type-check`, `npm run test`, `npm run build`). Confirm test suites actually collected and ran a nonzero number of tests.
4. **Strict Staging & Diff Hygiene**: Inspect `git status` and `git diff --cached --stat` before pushing to guarantee no `.env` files, credentials, temporary artifacts, or out-of-scope edits are included.
5. **No Bypassing**: If any security check or test fails, resolve the underlying defect and re-run the gate until green. Never suppress failing tests or bypass hooks with `--no-verify`.
</PRE_PUSH_GATE>
