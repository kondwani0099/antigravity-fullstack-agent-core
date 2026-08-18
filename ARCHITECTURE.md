# ARCHITECTURE.md — System Architecture Specification

This document details the architectural layout, component relationships, data flow, and boundary rules for **Antigravity Full-Stack Agent Core (AFAC)** applications.

---

## 1. System Architecture Blueprint

AFAC defaults to a decoupled, multi-tier client-server architecture:

```text
                    ┌───────────────────────────────┐
                    │            Browser            │
                    └───────────────┬───────────────┘
                                    │
                                    ▼
                    ┌───────────────────────────────┐
                    │      Vue 3 SPA (Frontend)     │
                    │   (Pinia / Router / TS)       │
                    └───────────────┬───────────────┘
                                    │ HTTP / JSON (REST API)
                                    ▼
                    ┌───────────────────────────────┐
                    │      FastAPI (Backend)        │
                    │  (Routers / Dependencies)     │
                    └───────────────┬───────────────┘
                                    │
             ┌──────────────────────┼──────────────────────┐
             ▼                      ▼                      ▼
    Services Layer         Repositories Layer          Auth Layer
   (Business Logic)        (SQLAlchemy ORM)        (JWT / OAuth2)
             │                      │
             └──────────────────────┘
                                    │
                                    ▼
                    ┌───────────────────────────────┐
                    │       PostgreSQL Database     │
                    └───────────────────────────────┘
```

---

## 2. Layer Isolation & Responsibilities

### Presentation Layer (Vue 3 SPA)
- **Responsibility**: Render UI components, manage local/global visual state, handle user input, and display API responses.
- **Boundaries**: Communicates strictly with the backend via centralized HTTP services. Does NOT execute direct SQL, secret evaluation, or server-side logic.

### API Gateway & Router Layer (FastAPI)
- **Responsibility**: Expose RESTful endpoints, validate HTTP request payloads with Pydantic v2 schemas, perform authorization checks, and serialize response payloads.
- **Boundaries**: Routers contain ZERO direct database queries. All business logic is delegated to the Services layer.

### Service Layer
- **Responsibility**: Execute core business workflows, enforce validation rules, orchestrate domain transactions, and raise domain-specific exceptions.
- **Boundaries**: Services MUST remain completely stateless so application instances can scale horizontally behind a load balancer.

### Repository / Data Access Layer
- **Responsibility**: Provide clean abstract interfaces for persisting and querying data via SQLAlchemy 2.0.
- **Boundaries**: Directly interacts with PostgreSQL tables. Eliminates N+1 query patterns by utilizing explicit joins and eager loading (`joinedload` / `selectinload`).

---

## 3. Core Architectural Constraints

1. **Statelessness**: Application servers MUST NOT store session state in local memory. All authentication state relies on signed JWTs or shared Redis caching.
2. **Scalability & Big-O**: All data fetching queries and loops MUST scale linearly \(\mathcal{O}(n)\) or logarithmically \(\mathcal{O}(\log n)\). Mandatory database indexes MUST be applied to frequently queried columns.
3. **Database Safety & Migrations**: Schema alterations MUST be executed through tracked Alembic migration scripts. Direct SQL DDL execution on production databases is strictly forbidden without prior human approval.
4. **Contract Stability**: Frontend interfaces and Backend schemas MUST stay synchronized. Any breaking change to request/response schemas requires updating both sides simultaneously along with API tests.

---

## 4. Architecture Decision Records (ADR)

Any proposed deviation from this architectural layout requires drafting an ADR in `docs/architecture/` with:
- **Title**: Short description of the structural change.
- **Context**: Rationale and underlying problem statement.
- **Proposed Solution**: Architectural diagrams and schema modifications.
- **Blast Radius Analysis**: Complete inventory of affected consumers and components.
- **Approval**: Explicit human confirmation before implementation.

---

<div align="center">
  <sub>AFAC Architecture Specification — Enforcing System Boundaries and Separation of Concerns</sub>
</div>
