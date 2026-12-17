# Add Go Language Support and Cloudflare `security-audit` Skill

## Objective
1. Add **Go (Golang)** as a first-class supported language across AFAC skills, agent personas, conventions, verification/security scripts, and documentation.
2. Vendor and integrate Cloudflare's MIT-licensed `security-audit` skill from `https://github.com/cloudflare/security-audit-skill` (`skills/security-audit/`) into `.agents/skills/security-audit/`.

## Scope Analysis
- **Requested Scope**:
  - Add Go language support across AFAC's skills, sub-agents, scripts, config, and docs.
  - Import the `security-audit` skill from `https://github.com/cloudflare/security-audit-skill` into `.agents/skills/security-audit/`.
- **Affected Files**:
  - **New**:
    - `.agents/skills/golang/SKILL.md`
    - `.agents/skills/security-audit/` (copied from `cloudflare/security-audit-skill/skills/security-audit` + MIT license attribution)
    - `docs/plans/add-golang-and-cloudflare-security-audit.md`
    - `docs/walkthroughs/add-golang-and-cloudflare-security-audit.md`
  - **Modified**:
    - `.agents/skills/code-quality/SKILL.md` (add `gofmt`, `go vet`, `golangci-lint`)
    - `.agents/skills/testing/SKILL.md` (add `go test -race ./...`, table-driven tests, `httptest`)
    - `.agents/skills/verification/SKILL.md` (mention Go checks)
    - `.agents/agents/backend-specialist.md` (add `golang` skill & Go backend responsibilities)
    - `.agents/agents/security-auditor.md` (add `security-audit` skill & Go security checks)
    - `.agents/config.json` (add `govulncheck` to `security.dependency_scanning`)
    - `scripts/verify.py` (add Go detection via `go.mod` and checks for `go test`, `go vet`, `golangci-lint`)
    - `scripts/security_check.py` (add `.go` to `ALLOWED_EXTENSIONS`)
    - `scripts/validate.py` (add `.agents/skills/golang/SKILL.md` and `.agents/skills/security-audit/SKILL.md` to `REQUIRED_PATHS`, update expected skill count from `9` to `11`)
    - `INSTRUCTIONS.md` (add Go backend conventions section + Go column in stack customization table)
    - `README.md` (document Go support and `golang` / `security-audit` skills)
    - `tests/test_verify.py` (add unit test coverage for Go detection in `verify.py`)
- **Dependencies**:
  - External repo `https://github.com/cloudflare/security-audit-skill` (MIT license) cloned temporarily to copy `skills/security-audit/` cleanly (no `.git`, symlinks resolved).
- **Side Effects**:
  - `scripts/validate.py` enforces exact skill count (`11` instead of `9`) and requires YAML frontmatter (`name`, `description`) in every `SKILL.md`.
  - `scripts/security_check.py` scans `.js`/`.json` files; we will verify no false positives are triggered by vendored Cloudflare skill files.
  - `scripts/verify.py` will add a `[GO]` section (reporting `SKIP` when no `go.mod` exists, matching `check_frontend()`'s `package.json` semantics).
- **Out-of-Scope Areas**:
  - No version bump (`v2.0.0` markers in `config.json`, `install.sh`, `install.ps1`, `CHANGELOG.md` remain untouched unless requested).
  - No unrelated refactoring of existing Python/Vue skills or unrelated files.
  - No pushing to GitHub until explicitly requested after verification.

## Implementation Steps
1. **Import Cloudflare `security-audit` skill**:
   - Clone `https://github.com/cloudflare/security-audit-skill.git` to a temporary directory.
   - Copy `skills/security-audit/` into `.agents/skills/security-audit/` (resolving symlinks, excluding `.git`) and include the upstream MIT `LICENSE` file for attribution.
   - Verify `.agents/skills/security-audit/SKILL.md` has valid YAML frontmatter (`name` and `description`) compatible with `scripts/validate.py`.
2. **Add Go skill & update existing skills**:
   - Create `.agents/skills/golang/SKILL.md` covering idiomatic Go, `cmd/`/`internal/` layout, `net/http`/Gin/Chi handlers, `context.Context`, error wrapping (`fmt.Errorf("%w", ...)`), parameterized SQL (`pgx`/`sqlc`/`database/sql`), concurrency safety, and security (`gosec`, `govulncheck`).
   - Update `.agents/skills/code-quality/SKILL.md`, `.agents/skills/testing/SKILL.md`, and `.agents/skills/verification/SKILL.md` to include Go standards.
3. **Update sub-agent personas & config**:
   - Update `.agents/agents/backend-specialist.md` to include `golang` in `skills` and Go responsibilities.
   - Update `.agents/agents/security-auditor.md` to include `security-audit` in `skills` and Go security checks.
   - Add `"govulncheck"` to `security.dependency_scanning` in `.agents/config.json`.
4. **Update scripts & tests**:
   - Add Go detection (`go.mod`) and checks (`go vet`, `go test`, `golangci-lint`) to `scripts/verify.py`.
   - Add `.go` to `ALLOWED_EXTENSIONS` in `scripts/security_check.py`.
   - Register `.agents/skills/golang/SKILL.md` and `.agents/skills/security-audit/SKILL.md` in `scripts/validate.py` and update the skill count from `9` to `11`.
   - Add Go verification test coverage in `tests/test_verify.py`.
5. **Update documentation**:
   - Update `INSTRUCTIONS.md` and `README.md` to document Go conventions and the new `golang` and `security-audit` skills.
6. **Verify & review**:
   - Run `python scripts/validate.py`, `python scripts/security_check.py`, `python scripts/verify.py`, and `pytest` / `unittest`.
   - Inspect `git diff` and write walkthrough in `docs/walkthroughs/add-golang-and-cloudflare-security-audit.md`.

## Risks & Mitigations
- **Frontmatter mismatch**: If Cloudflare's `SKILL.md` uses a non-standard frontmatter layout, `scripts/validate.py` will fail. Mitigation: inspect `SKILL.md` frontmatter immediately after copy and ensure `name` and `description` pass `validate.py`.
- **Static security scanner false positives**: Cloudflare's `security-audit` includes `.cjs` scripts and test fixtures that might contain patterns matching `scripts/security_check.py`. Mitigation: run `python scripts/security_check.py` after copying and verify zero false positives (or scope exclusions cleanly if needed).
- **Network requirement**: Cloning `cloudflare/security-audit-skill` requires network access outside the sandbox.

## Acceptance Criteria
- [ ] `.agents/skills/golang/SKILL.md` exists with valid frontmatter and Go engineering directives.
- [ ] `.agents/skills/security-audit/` contains Cloudflare's `security-audit` skill and MIT `LICENSE`.
- [ ] Go is integrated into `INSTRUCTIONS.md`, `README.md`, `.agents/config.json`, `backend-specialist.md`, `security-auditor.md`, `code-quality`, `testing`, `verification`, `scripts/verify.py`, and `scripts/security_check.py`.
- [ ] `python scripts/validate.py` exits `0`.
- [ ] `python scripts/security_check.py` exits `0`.
- [ ] `pytest` / `unittest` suite (`tests/test_validate.py`, `tests/test_verify.py`) passes with nonzero executed tests.
- [ ] `python scripts/verify.py` runs cleanly and reports accurate `[PASS]`/`[SKIP]` statuses including the Go section.
