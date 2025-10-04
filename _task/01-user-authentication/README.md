# Epic 01: User Authentication - Complete Registration, Login/Logout

**Status:** Partially Implemented
**Priority:** High
**Tech Stack:** Django 4.2.23 + Vue 3 + TypeScript + Vite + Tailwind CSS

---

## Epic Overview

Complete the user authentication system with registration, login, and logout functionality using email/password authentication. The backend login/logout is already implemented and fully tested (92% coverage, 67 tests). This epic focuses on adding user registration (backend) and building the complete frontend UI.

---

## Existing Implementation Summary

### ✅ Backend - Already Implemented

**Models** (`core/models.py`):
- Custom User model with email as USERNAME_FIELD
- CustomUserManager for email-based user creation
- Email normalization and password hashing

**API Endpoints** (`core/views.py`):
- POST /api/auth/login/ - Email/password login
- POST /api/auth/logout/ - Session destruction
- GET /api/health/ - Health check

**Serializers** (`core/serializers.py`):
- LoginSerializer - Email/password validation
- UserSerializer - User data output

**Tests** (41 auth tests, 92% coverage):
- test_auth_models.py - User model tests (11 tests)
- test_auth_endpoints.py - Login/logout API tests (15 tests)
- test_auth_protection.py - Protected route tests (9 tests)
- test_auth_fixtures.py - Fixture loading tests (6 tests)

**Fixtures** (`core/fixtures/users.json`):
- 4 test users with hashed passwords
- alice@example.com / bob@example.com / charlie@example.com / admin@example.com

**Protection**:
- Homepage requires authentication
- Unauthenticated users redirected to /login/
- Session-based authentication

### ❌ Missing Implementation

**Backend:**
- User registration endpoint (POST /api/auth/register/)
- Registration serializer with validation
- Registration tests

**Frontend (0% coverage):**
- Login page/component
- Registration page/component
- Logout functionality
- Authentication state management (Pinia store)
- Route guards for protected routes
- API service layer for auth endpoints
- Form validation
- Error handling and user feedback
- All frontend tests

---

## Task Breakdown

### Task 01: Backend - User Registration Endpoint
**File:** `01-registration-endpoint.md`
**Priority:** High
**Status:** Not Started
**Estimated Effort:** 2-3 hours

### Task 02: Frontend - Authentication Store (Pinia)
**File:** `02-auth-store.md`
**Priority:** High
**Status:** Not Started
**Estimated Effort:** 2-3 hours

### Task 03: Frontend - API Service Layer
**File:** `03-api-service.md`
**Priority:** High
**Status:** Not Started
**Estimated Effort:** 1-2 hours

### Task 04: Frontend - Login Page Component
**File:** `04-login-page.md`
**Priority:** High
**Status:** Not Started
**Estimated Effort:** 3-4 hours

### Task 05: Frontend - Registration Page Component
**File:** `05-registration-page.md`
**Priority:** High
**Status:** Not Started
**Estimated Effort:** 3-4 hours

### Task 06: Frontend - Route Guards
**File:** `06-route-guards.md`
**Priority:** Medium
**Status:** Not Started
**Estimated Effort:** 2 hours

### Task 07: Frontend - Logout Functionality
**File:** `07-logout-functionality.md`
**Priority:** Medium
**Status:** Not Started
**Estimated Effort:** 1-2 hours

### Task 08: Integration Testing - End-to-End Flows
**File:** `08-e2e-integration.md`
**Priority:** Medium
**Status:** Not Started
**Estimated Effort:** 2-3 hours

---

## Implementation Order

**Phase 1: Backend Registration (Task 01)**
1. Create registration endpoint
2. Add validation and tests
3. Integrate with existing auth system

**Phase 2: Frontend Foundation (Tasks 02-03)**
1. Build authentication state store
2. Create API service layer
3. Set up TypeScript types

**Phase 3: UI Components (Tasks 04-05)**
1. Build login page with form validation
2. Build registration page
3. Add error handling and UX feedback

**Phase 4: Integration (Tasks 06-08)**
1. Implement route guards
2. Add logout functionality
3. End-to-end testing

---

## Success Criteria

- [ ] User can register with email/password
- [ ] User can login with email/password
- [ ] User can logout
- [ ] Protected routes redirect to login
- [ ] After login, user redirected to intended page
- [ ] Form validation provides clear error messages
- [ ] Backend maintains 80%+ test coverage
- [ ] Frontend achieves 80%+ test coverage
- [ ] All tests automated (no manual testing)
- [ ] Session management works correctly
- [ ] Email validation prevents duplicates
- [ ] Password requirements enforced

---

## Technical Constraints

**Backend:**
- Django 4.2.23
- Django REST Framework
- Session-based authentication (not JWT)
- Email as username field (already implemented)
- pytest-django for testing

**Frontend:**
- Vue 3 with Composition API
- TypeScript
- Pinia for state management
- Vue Router for routing
- Tailwind CSS for styling
- Vitest for testing
- Axios or Fetch API for HTTP requests

**Integration:**
- CORS configured for development
- Single server in production (Django serves Vue)
- API prefix: /api/
- Session cookies for auth state

---

## Dependencies

**External:**
- All tasks depend on existing Django/Vue 3 skeleton (EXISTS)
- Tasks 02-08 depend on Task 01 (registration endpoint)
- Tasks 04-07 depend on Task 02 (auth store)
- Tasks 04-07 depend on Task 03 (API service)
- Task 08 depends on all previous tasks

**Internal:**
- Existing User model (core/models.py)
- Existing LoginView/LogoutView (core/views.py)
- Existing test infrastructure (pytest-django, Vitest)

---

## Authorization Rules

**Registration:**
- Public endpoint (no auth required)
- Email must be unique
- Password must meet minimum requirements (8+ characters)
- Account created in inactive state (is_active=True by default)

**Login:**
- Public endpoint (no auth required)
- Session created on successful auth
- Failed attempts logged (security)

**Logout:**
- Authenticated users only
- Session destroyed on logout

**Protected Routes:**
- Authenticated users only
- Redirect to /login/ if not authenticated
- Preserve intended destination for post-login redirect

---

## Testing Strategy

**Backend Tests:**
- Unit tests for registration serializer
- Unit tests for registration view
- Integration tests for registration flow
- Edge cases: duplicate email, weak password, invalid email
- Security tests: SQL injection, XSS prevention

**Frontend Tests:**
- Unit tests for auth store actions/getters
- Unit tests for API service methods
- Component tests for login form
- Component tests for registration form
- Integration tests for complete auth flows
- E2E tests for user journeys

**Coverage Target:**
- Backend: Maintain 80%+ (currently 92%)
- Frontend: Achieve 80%+ (currently 0%)

---

## Notes

- Backend authentication is production-ready (92% coverage, 41 tests)
- Frontend is greenfield - no existing auth UI
- Leverage Tailwind CSS for consistent styling with existing views
- Follow Vue 3 Composition API patterns
- Use existing test fixtures for development testing
- Consider accessibility (ARIA labels, keyboard navigation)
