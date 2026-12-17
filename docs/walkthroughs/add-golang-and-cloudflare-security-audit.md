# Walkthrough: Add Go Language Support and Cloudflare `security-audit` Skill

## Summary of Changes

### 1. Cloudflare `security-audit` Skill Integration
- Vendored Cloudflare's MIT-licensed `security-audit` skill from `https://github.com/cloudflare/security-audit-skill` (`skills/security-audit/`) into `.agents/skills/security-audit/`, including the upstream `LICENSE`.
- Linked `security-audit` to `.agents/agents/security-auditor.md` alongside AFAC's existing `security` skill.

### 2. Go (Golang) Language Support
- Created `.agents/skills/golang/SKILL.md` with idiomatic Go directives (`cmd/`/`internal/` layout, `net/http`/Gin/Chi handlers, `context.Context`, error wrapping, parameterized SQL, concurrency safety, and Go testing/security).
- Updated `.agents/skills/code-quality/SKILL.md` (`gofmt`, `go vet`, `golangci-lint`), `.agents/skills/testing/SKILL.md` (`go test -race ./...`, table-driven tests, `httptest`), and `.agents/skills/verification/SKILL.md`.
- Updated `.agents/agents/backend-specialist.md` to include `golang` and Go backend responsibilities.
- Added `"govulncheck"` to `security.dependency_scanning` in `.agents/config.json`.
- Updated `scripts/verify.py` with `check_go()` (`go.mod` detection + `go vet ./...`, `go test ./...`, `golangci-lint run`) and added unit test coverage in `tests/test_verify.py`.
- Added `.go` to `ALLOWED_EXTENSIONS` in `scripts/security_check.py`.
- Registered `.agents/skills/golang/SKILL.md` and `.agents/skills/security-audit/SKILL.md` in `scripts/validate.py` and updated the expected skill count from `9` to `11`.
- Documented Go conventions and both new skills in `INSTRUCTIONS.md` and `README.md`.

## Verification Results
- `python scripts/validate.py`: **PASS** (`AFAC Antigravity structural validation: OK`)
- `python scripts/security_check.py`: **PASS** (`Zero security violations detected.`)
- `python scripts/verify.py`:
  - `[BACKEND] pytest`: **PASS** (`6 passed in 2.30s`)
  - `[SECURITY] secrets & static analysis`: **PASS**
  - `[BACKEND] ruff`, `[BACKEND] mypy`, `[GO] go.mod`, `[FRONTEND] package.json`: **SKIP** (tools not installed / no `go.mod` or `package.json` in this core OS repository — expected `RESULT: INCOMPLETE`).
