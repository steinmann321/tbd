# Implementation Commands

## Epic: User Authentication

- [ ] Wave 1: Backend Registration
Implement the following list of tasks in exact this order using the tdd-orchestrator agent:
- _task/01-user-authentication/01-registration-endpoint.md
Run all tests after implementation until the full test suite is green again

- [ ] Wave 2: Frontend Authentication Foundation
Implement the following list of tasks in exact this order using the general-purpose agent:
- Create Pinia authentication store (src/stores/auth.ts)
- Create API service layer (src/services/api.ts)
Run all tests after implementation until the full test suite is green again

- [ ] Wave 3: Frontend Login UI
Implement the following list of tasks in exact this order using the general-purpose agent:
- _task/01-user-authentication/04-login-page.md
Run all tests after implementation until the full test suite is green again

- [ ] Wave 4: Frontend Registration UI
Implement the following list of tasks in exact this order using the general-purpose agent:
- Create RegistrationView component (src/views/RegistrationView.vue)
- Add registration route to router
Run all tests after implementation until the full test suite is green again

- [ ] Wave 5: Route Guards and Logout
Implement the following list of tasks in exact this order using the general-purpose agent:
- Implement route guards for protected routes
- Add logout functionality to navigation
Run all tests after implementation until the full test suite is green again

- [ ] Wave 6: End-to-End Integration
Implement the following list of tasks in exact this order using the test-automator agent:
- Create E2E tests for complete authentication flows
- Test registration → login → protected route → logout workflow
Run all tests after implementation until the full test suite is green again
