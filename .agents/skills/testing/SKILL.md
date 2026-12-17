---
name: testing
description: Guidance for backend pytest and Go (`go test`) strategies, frontend Vitest testing, API contract validation, and edge case coverage.
---

# Testing Skill Directive

<GUIDELINES>
1. **Python Backend Testing (`pytest`)**: Write tests in `backend/tests/`. Cover API routes, authentication workflows, service logic, and database operations using test fixtures.
2. **Go Backend Testing (`go test`)**: Write table-driven `*_test.go` unit tests and HTTP handler tests using `net/http/httptest`. Run with `go test -race ./...` to catch data races.
3. **Frontend Testing (`Vitest`)**: Write unit and component tests in `frontend/tests/`. Cover Pinia stores, composables, and component rendering.
4. **API Contract Validation**: Verify backend response models match frontend TypeScript interfaces.
5. **Edge Case Coverage**: Test invalid inputs, missing fields, unauthorized requests, expired tokens, and boundary conditions.
6. **Failure-First Coverage (Default)**: Every endpoint/route must include at least one failure-case (negative) test in addition to the happy path — invalid payloads (→ 422/400), missing/non-existent resources (→ 404), unauthorized/forbidden (→ 401/403), and duplicate or conflicting inputs (→ 409/422). Do not ship happy-path-only suites unless the user explicitly requests it.
7. **Prove Tests Run**: After writing tests, confirm they are discovered and executed with a nonzero collected count (e.g. "5 passed" or Go `ok` packages). A suite that collects zero tests, or a runner reported as "not configured" or skipped, is NOT a pass — surface it to the user instead of claiming success.
8. **No Test Suppression**: Never comment out failing assertions or delete tests to force a green build.
</GUIDELINES>
