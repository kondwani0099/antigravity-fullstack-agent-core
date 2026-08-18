# Add JWT Authentication

## Objective
Add secure JWT authentication and user registration for the FastAPI backend and Vue 3 frontend.

## Current State
The backend currently exposes unauthenticated endpoints, and the frontend lacks login state.

## Implementation Steps
1. Add User database model (`backend/app/models/user.py`) and Alembic migration.
2. Add password hashing using `bcrypt` (`backend/app/core/security.py`).
3. Add `/api/v1/auth/login` and `/api/v1/auth/register` endpoints.
4. Add JWT token generation and validation dependency (`backend/app/dependencies/auth.py`).
5. Add Pinia auth store (`frontend/src/stores/auth.ts`) and Vue Router navigation guards.
6. Add login and registration views (`frontend/src/views/LoginView.vue`).
7. Write backend pytest suite (`backend/tests/test_auth.py`) and Vitest store tests (`frontend/tests/test_auth.ts`).

## Acceptance Criteria
- [ ] Users can register with valid credentials.
- [ ] Invalid passwords or non-existent usernames return HTTP 401.
- [ ] Protected endpoints reject unauthenticated HTTP requests.
- [ ] JWT tokens expire after configured duration.
- [ ] Passwords are never stored in plaintext.
