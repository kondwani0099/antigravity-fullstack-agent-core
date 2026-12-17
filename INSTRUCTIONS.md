# INSTRUCTIONS.md — Engineering Conventions

This file defines project-specific engineering conventions and coding standards for **Antigravity Full-Stack Agent Core (AFAC)**.

---

## 1. Backend Engineering Conventions (FastAPI + Python)

### Architecture & Layering
- **Routers (`backend/app/api/`)**: Handle HTTP requests/responses, route definition, path parameters, and query parameters. Routers MUST delegate business logic directly to services.
- **Schemas (`backend/app/schemas/`)**: Pydantic v2 schemas for strict request payload validation and response serialization. Never return raw ORM models directly to the API client.
- **Services (`backend/app/services/`)**: Implement core domain and business logic. Services MUST be stateless and reusable.
- **Repositories (`backend/app/repositories/`)**: Encapsulate persistence logic and database queries using SQLAlchemy 2.0.
- **Models (`backend/app/models/`)**: Declarative SQLAlchemy models. All models MUST specify explicit table names and column constraints.
- **Dependencies (`backend/app/dependencies/`)**: Utilize FastAPI's `Depends()` for authentication, DB session injection, and shared resource management.

### Coding & Security Rules
- **No Hardcoded Credentials**: Inject configuration strictly through environment variables (`backend/app/core/config.py` using `pydantic-settings`).
- **Async Execution**: Use `async def` for I/O bound endpoints and repository calls.
- **Error Handling**: Raise standard `HTTPException` with explicit status codes and error models. Do not expose internal traceback strings to end-users.
- **Type Annotations**: Require strict type hinting on all function signatures. Verify with `mypy`.

---

## 2. Backend Engineering Conventions (Go / Golang)

### Architecture & Layering
- **Entrypoints (`cmd/<app>/main.go`)**: Wire configuration, dependencies, HTTP server, and graceful shutdown (`signal.NotifyContext`).
- **Handlers (`internal/handler/`)**: Handle HTTP routing (`net/http`, Gin, or Chi), bounded JSON decoding (`http.MaxBytesReader`), request validation, and response serialization. Delegate business logic to services.
- **Services (`internal/service/`)**: Stateless domain and business logic accepting `ctx context.Context` as the first parameter.
- **Repositories (`internal/repository/`)**: Encapsulate persistence using parameterized SQL queries (`database/sql`, `pgx`, or `sqlc`). Never construct SQL with string formatting.
- **Models & Config (`internal/model/`, `internal/config/`)**: Explicit domain structs and environment-injected configuration (no hardcoded secrets).

### Coding, Testing & Security Rules
- **Explicit Error Handling**: Always check errors; wrap with `fmt.Errorf("...: %w", err)` and match with `errors.Is` / `errors.As`. Never panic in handlers.
- **Concurrency Safety**: Tie background goroutines to `ctx.Done()`, protect shared state, and verify with `go test -race ./...`.
- **Static Analysis & Security**: Run `gofmt`, `go vet ./...`, `golangci-lint run`, `gosec`, and `govulncheck ./...`.

---

## 3. Frontend Engineering Conventions (Vue 3 + TypeScript)

### Component & State Architecture
- **Composition API**: Use Vue 3 `<script setup lang="ts">` for all components.
- **TypeScript**: Define explicit TypeScript interfaces in `frontend/src/types/` for all data entities, API responses, and component props.
- **State Management**: Use Pinia stores (`frontend/src/stores/`) for shared application state. Never mutate store state directly inside components—use actions.
- **Centralized API Services**: Place all API network requests inside service modules (`frontend/src/services/`). Components must call services or stores, never invoke `fetch` / `axios` directly in template logic.
- **No Heavy Component Logic**: Keep components focused on UI rendering and user interactions. Move complex data transformations into composables (`frontend/src/composables/`) or services.

### Styling & UI Rules
- Use CSS variables or utility tokens defined in `frontend/src/assets/` for color palettes, spacing, and typography.
- Ensure all interactive elements have accessible attributes and unique `id` or `data-testid` attributes for automated testing.

---

## 4. Stack Customization & Adaptation

AFAC conventions can be adapted for any stack:

| Concept | FastAPI + Vue (Reference) | Go (net/http / Gin / Chi) | Next.js + React | Node / Express + React | Django + React |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **API Layer** | FastAPI Routers | `internal/handler/` (`net/http`, Gin, Chi) | Next.js App Router API Routes | Express Controllers | Django REST Framework Views |
| **Validation** | Pydantic v2 | Struct tags (`validator`) + bounded JSON decode | Zod / TypeBox | Joi / Zod | DRF Serializers |
| **State** | Pinia | Stateless services + Redis/DB | Zustand / Redux Toolkit | Redux / Zustand | Context API / Redux |
| **Database** | SQLAlchemy + Alembic | `pgx` / `sqlc` + `golang-migrate` | Prisma / Drizzle | TypeORM / Prisma | Django ORM + Migrations |
| **Testing** | pytest + Vitest | `go test -race ./...` + `httptest` | Jest / Vitest + Playwright | Jest + Supertest | pytest-django + Cypress |

To adapt AFAC to your stack, simply update this document to reflect your framework's layer naming and conventions.

---

<div align="center">
  <sub>AFAC Engineering Conventions — Enforced across Backend & Frontend Modules</sub>
</div>
