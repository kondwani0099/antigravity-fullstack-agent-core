# Antigravity Full-Stack Agent Core (AFAC)

> **Transform AI coding from uncontrolled code generation into a disciplined software-engineering workflow.**

[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg?style=flat-square)](https://github.com/kondwani0099/antigravity-fullstack-agent-core/releases/tag/v2.0.0)
[![Platform](https://img.shields.io/badge/platform-Google_Antigravity_IDE-8A2BE2.svg?style=flat-square)](https://antigravity.google)
[![Architecture](https://img.shields.io/badge/architecture-FastAPI_%2B_Vue.js_(Reference)-009688.svg?style=flat-square)](#technology-stack)
[![Stack Customization](https://img.shields.io/badge/customization-Stack_Agnostic_OS-orange.svg?style=flat-square)](#-stack-customization--flexibility)

---

## 🎯 Project Mission

**Antigravity Full-Stack Agent Core (AFAC)** is a reusable, deterministic AI engineering workspace for building, modifying, testing, reviewing, and verifying **FastAPI + Vue.js applications** (and customizable for any technology stack) using **Google Antigravity IDE** and AI coding agents.

AFAC is not an application feature. It is an **AI engineering operating system for your repository**.

Its purpose is to prevent uncontrolled AI coding by giving agents:
* **Persistent project context**
* **Explicit engineering rules**
* **Architectural boundaries**
* **Security constraints**
* **Specialized sub-agents**
* **Reusable skills**
* **MCP integrations**
* **Structured planning**
* **Task tracking**
* **Verification loops**
* **Code-review requirements**
* **Browser-based verification**
* **Controlled autonomous execution**

### Core Guiding Principle

> **The human defines the system, constraints, requirements, and acceptance criteria. The AI agent plans and executes within those boundaries. Automated verification and human review determine whether the work is accepted.**

---

## 🚀 Quick Start

Run the reproducible installer to bootstrap your current repository. The installer will safely copy managed files, validate schema integrity, and automatically back up existing states.

### Linux / macOS / WSL
```bash
curl -fsSL https://raw.githubusercontent.com/kondwani0099/antigravity-fullstack-agent-core/v2.0.0/install.sh | bash
```

### Windows PowerShell
```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force; iwr -useb https://raw.githubusercontent.com/kondwani0099/antigravity-fullstack-agent-core/v2.0.0/install.ps1 | iex
```

> **Note**: Copy `.agents/antigravity-settings.example.json` manually to `~/.gemini/antigravity-cli/settings.json` to adapt global CLI permissions to your environment.

---

## ⚡ Stack Customization & Flexibility

> [!IMPORTANT]
> **Adaptable to Any Technology Stack!**
> While AFAC ships with **FastAPI + Vue.js** as its primary default reference stack, the core protocol, sub-agent personas, skills, and verification loops are designed to be **completely stack-agnostic and customizable**.
>
> You can easily tailor AFAC for:
> - **Frontend**: Next.js, React, SvelteKit, Angular, Nuxt
> - **Backend**: Node.js / Express / NestJS, Django, Go (Gin/Fiber), Ruby on Rails, Spring Boot
> - **Database**: PostgreSQL, MySQL, MongoDB, SQLite, Prisma, TypeORM
> - **Testing**: Jest, Vitest, Pytest, Cypress, Playwright
>
> To customize for your stack:
> 1. Update backend/frontend conventions in [`INSTRUCTIONS.md`](file:///c:/Users/RENOCKS/Desktop/gde/antigravity-fullstack-agent-core/INSTRUCTIONS.md) and [`ARCHITECTURE.md`](file:///c:/Users/RENOCKS/Desktop/gde/antigravity-fullstack-agent-core/ARCHITECTURE.md).
> 2. Add or replace framework skills in `.agents/skills/` (e.g. create `.agents/skills/react` or `.agents/skills/django`).
> 3. Update [`scripts/verify.py`](file:///c:/Users/RENOCKS/Desktop/gde/antigravity-fullstack-agent-core/scripts/verify.py) to detect and run your stack's test runner and linters.

> [!NOTE]
> **Boundary Concept Folders (`backend/` and `frontend/`)**:
> In this core operating system repository, the `backend/` and `frontend/` directories serve as architectural boundary references for agents operating on target fullstack projects. No pre-built application source code is generated in this core repository by default.

---

## 1. Core Engineering Philosophy

AFAC enforces a mandatory step-by-step delivery protocol:

```text
UNDERSTAND
    ↓
EXPLORE
    ↓
PLAN
    ↓
APPROVE
    ↓
ACT
    ↓
VERIFY
    ↓
REVIEW
    ↓
DOCUMENT
```

Never default to anti-pattern workflows:
```text
PROMPT → GENERATE CODE → "Done" (Anti-pattern!)
```

The agent must produce evidence for important changes.

---

## 2. Default Reference Stack

### Backend
* **Languages**: Python 3.12+ (FastAPI) & Go 1.22+ (`net/http`, Gin, Chi)
* **Framework**: FastAPI / Go stdlib (`net/http`), Gin, or Chi
* **Validation**: Pydantic v2 / Go struct validation
* **ORM & Database**: SQLAlchemy 2.0 + PostgreSQL / `pgx` + `sqlc`
* **Migrations**: Alembic / `golang-migrate`
* **Testing & Quality**: `pytest`, `Ruff`, `mypy` | `go test -race`, `go vet`, `golangci-lint`, `gosec`, `govulncheck`

### Frontend
* **Framework**: Vue 3 (Composition API `<script setup>`)
* **Language**: TypeScript
* **Build Tool**: Vite
* **State Management**: Pinia
* **Routing**: Vue Router
* **Testing & Quality**: `Vitest`, `ESLint`, `Prettier`

---

## 3. Repository Architecture

```text
antigravity-fullstack-agent-core/
│
├── AGENTS.md                  # Highest-priority policy file (Source of Truth)
├── README.md                  # Workspace overview & stack customization guide
├── SECURITY.md                # Security constraints & vulnerability policy
├── ARCHITECTURE.md            # System architecture & layer isolation rules
├── INSTRUCTIONS.md            # Project-specific engineering conventions
├── TASKS.md                   # Task matrix (In Progress, Planned, Completed)
├── CHANGELOG.md               # Version history & architecture updates
│
├── .agents/
│   ├── agents/                # L9 Expert Sub-Agents
│   │   ├── planner.md
│   │   ├── implementer.md
│   │   ├── reviewer.md
│   │   ├── security-auditor.md
│   │   ├── backend-specialist.md
│   │   ├── frontend-specialist.md
│   │   ├── testing-specialist.md
│   │   └── browser-tester.md
│   │
│   ├── skills/                # Reusable Skill Directives
│   │   ├── architecture/
│   │   ├── fastapi/
│   │   ├── golang/
│   │   ├── vue/
│   │   ├── database/
│   │   ├── security/
│   │   ├── security-audit/
│   │   ├── pre-push-gate/
│   │   ├── testing/
│   │   ├── code-quality/
│   │   └── verification/
│   │
│   └── mcp_config.json        # MCP Server Integrations
│
├── scripts/
│   ├── verify.py              # Automated verification & self-healing test runner
│   ├── project_analyzer.py    # Stack & architecture structure inspector
│   ├── security_check.py      # Secret scanner & static security analyzer
│   ├── pre_push.py            # Pre-push & pre-CI/CD security + testing gate
│   └── generate_report.py     # Verification report generator
│
├── backend/                   # Backend architecture boundary (Reference layout)
├── frontend/                  # Frontend architecture boundary (Reference layout)
│
├── docs/                      # Agent artifacts & project documentation
│   ├── architecture/
│   ├── plans/
│   ├── tasks/
│   ├── walkthroughs/
│   └── verification/
│
└── examples/                  # Workflow demonstrations
    ├── good-agent-workflow/
    └── bad-agent-workflow/
```

---

## 4. Sub-Agent Roles

AFAC features 8 specialized sub-agents:

1. 📋 **Planner Agent** (`.agents/agents/planner.md`): Requirements analysis, risk assessment, non-destructive implementation planning (`docs/plans/`).
2. 🔨 **Implementer Agent** (`.agents/agents/implementer.md`): Incremental code implementation following approved plans and conventions.
3. 🔍 **Reviewer Agent** (`.agents/agents/reviewer.md`): Code diff audits, contract preservation, scope drift detection, and side-effect reviews.
4. 🛡️ **Security Auditor** (`.agents/agents/security-auditor.md`): Secret scanning, authentication/authorization audits, input validation, SQL injection prevention.
5. 🐍 **Backend Specialist** (`.agents/agents/backend-specialist.md`): FastAPI, Pydantic, SQLAlchemy, Alembic migrations, database optimization.
6. 💚 **Frontend Specialist** (`.agents/agents/frontend-specialist.md`): Vue 3, TypeScript, Pinia, Vue Router, API services, layout design.
7. 🧪 **Testing Specialist** (`.agents/agents/testing-specialist.md`): Unit, integration, and API test strategies for backend and frontend.
8. 🌐 **Browser Tester** (`.agents/agents/browser-tester.md`): Automated UI testing, flow recording, and visual evidence gathering via browser subagent.

---

## 5. Reusable Skills

Skills provide instant domain expertise to agents:

- 🏛️ [`architecture`](file:///.agents/skills/architecture/SKILL.md): System boundaries, layer isolation, Big-O complexity, ADR generation.
- ⚡ [`fastapi`](file:///.agents/skills/fastapi/SKILL.md): Router design, dependency injection, Pydantic v2 schemas, async endpoints.
- 🐹 [`golang`](file:///.agents/skills/golang/SKILL.md): Idiomatic Go backend services (`cmd/`/`internal/`), HTTP handlers, context propagation, error wrapping, parameterized SQL, concurrency safety, and Go testing/security.
- 💚 [`vue`](file:///.agents/skills/vue/SKILL.md): Vue 3 `<script setup>`, Pinia stores, composables, Vue Router navigation guards.
- 🗄️ [`database`](file:///.agents/skills/database/SKILL.md): SQLAlchemy 2.0 models, Alembic migrations, index optimization, N+1 query elimination.
- 🔒 [`security`](file:///.agents/skills/security/SKILL.md): OWASP Top 10 mitigation, secret scanning, CSRF/CORS, input sanitization.
- 🛡️ [`security-audit`](file:///.agents/skills/security-audit/SKILL.md): Cloudflare's multi-phase security audit skill (diff review, unit review, threat modeling, and six-phase vulnerability auditing; MIT-licensed).
- 🚦 [`pre-push-gate`](file:///.agents/skills/pre-push-gate/SKILL.md): Mandatory pre-push and pre-CI/CD gate running structural validation, security scans, and test suites (`scripts/pre_push.py`) before pushing.
- 🧪 [`testing`](file:///.agents/skills/testing/SKILL.md): pytest & Vitest strategies, mock isolation, edge-case analysis.
- 🧼 [`code-quality`](file:///.agents/skills/code-quality/SKILL.md): Ruff, mypy, ESLint, Prettier configuration and enforcement.
- ✅ [`verification`](file:///.agents/skills/verification/SKILL.md): Automated verification pipeline execution and self-healing loops.

---

## 6. Slash Commands

Use shortcuts to control autonomous execution:

- `/goal`: Instructs the agent to work autonomously toward the defined objective until all acceptance criteria are satisfied and verified.
- `/grill-me`: Triggers an interactive developer interview before implementation to clarify requirements, edge cases, security, and architecture.
- `/schedule`: Defines an autonomous recurring task or scheduled check with scope limits and verification rules.

---

## 7. Verification Loop (`scripts/verify.py`)

Run automated verification:

```bash
python scripts/verify.py
```

`scripts/verify.py` automatically detects your project stack and runs applicable checks:
- **Backend (Python)**: `pytest`, `ruff check .`, `mypy .`
- **Backend (Go)**: `go vet ./...`, `go test ./...`, `golangci-lint run`
- **Frontend**: `npm run lint`, `npm run type-check`, `npm run test`, `npm run build`
- **Security**: `python scripts/security_check.py`
- **Structure**: `python scripts/project_analyzer.py`

Each check reports one of three statuses:
- `[PASS]` — the check actually ran and succeeded.
- `[FAIL]` — the check ran and reported errors.
- `[SKIP]` — the check did **NOT** run (not configured, tool missing, or no tests found).

A `RESULT: INCOMPLETE` (exit code 2) means some checks were skipped and those were **not actually tested** — it is not a pass. Do not treat a bare `[PASS]`/`[SKIP]` mixture as full verification.

---

## 8. Definition of Done

A task is complete ONLY when:

- [ ] Requirement understood & scope defined
- [ ] Implementation plan created in `docs/plans/`
- [ ] Code implemented incrementally without unrelated edits
- [ ] Tests added/updated
- [ ] Backend checks passed (`pytest`, `ruff`, `mypy`)
- [ ] Frontend checks passed (`lint`, `type-check`, `test`, `build`)
- [ ] Security audit completed (no secrets, safe queries)
- [ ] Integration verified
- [ ] Browser workflow verified (where applicable)
- [ ] Diff reviewed against requirements
- [ ] Documentation updated
- [ ] Final walkthrough produced

---

## 9. Non-Negotiable Rules

The AI Agent must **NEVER**:
1. Fabricate test results or browser test output.
2. Expose secrets or commit credentials / `.env` files.
3. Perform destructive database operations without human approval.
4. Rewrite unrelated code or perform out-of-scope refactoring.
5. Disable security controls or suppress failing tests to achieve a green build.
6. Modify files outside defined task boundaries.

---

## 📚 References & Documentation

Explore the official Antigravity documentation to understand the mechanics powering AFAC:
- [Best Practices](https://antigravity.google/docs/cli/best-practices)
- [Plugins and Skills](https://antigravity.google/docs/cli/plugins)
- [Subagents](https://antigravity.google/docs/cli/subagents)
- [Model Context Protocol (MCP)](https://antigravity.google/docs/cli/mcp)
- [Permissions and Sandbox](https://antigravity.google/docs/cli/permissions)

---

<div align="center">
  <sub>Antigravity Full-Stack Agent Core — Engineered for Gemini & Antigravity IDE</sub>
</div>
