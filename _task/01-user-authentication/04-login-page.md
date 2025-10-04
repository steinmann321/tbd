# Task: Frontend Login Page Component

**Epic:** 01-user-authentication
**Task ID:** 01-04
**Status:** Not Started
**Priority:** High
**Estimated Effort:** 3-4 hours

---

## Title
Build Vue 3 login page with email/password form, validation, and error handling

## Description
Create a complete login page component using Vue 3 Composition API, TypeScript, and Tailwind CSS. The page must provide an intuitive login form that integrates with the existing backend login endpoint, handles authentication state via Pinia store, and provides clear user feedback for errors and success states.

## Functional Requirements

### Login Page Specification

**Route:** `/login`
**Component:** `src/views/LoginView.vue`
**Access:** Public (no authentication required)

**User Interface Elements:**
1. **Page Title/Header:** "Login to Your Account"
2. **Email Input Field:**
   - Label: "Email Address"
   - Type: email
   - Placeholder: "your@email.com"
   - Required field indicator (*)
   - Auto-focus on page load

3. **Password Input Field:**
   - Label: "Password"
   - Type: password
   - Placeholder: "Enter your password"
   - Required field indicator (*)
   - Show/hide password toggle button

4. **Login Button:**
   - Text: "Login"
   - Disabled while loading
   - Shows loading spinner during request

5. **Registration Link:**
   - Text: "Don't have an account? Register"
   - Links to /register route

6. **Error Display:**
   - Shows validation errors (client-side)
   - Shows API errors (invalid credentials)
   - Clear error styling (red text, error icon)

7. **Success Feedback:**
   - Brief success message before redirect
   - Or immediate redirect to intended destination

### Behavior Specification

**Form Validation (Client-Side):**
- Email field:
  - Required: "Email is required"
  - Format: "Please enter a valid email address"

- Password field:
  - Required: "Password is required"
  - Minimum: "Password must be at least 8 characters" (if validated)

**Form Submission:**
1. Validate all fields client-side
2. Display any validation errors
3. If valid, disable form and show loading state
4. Call authStore.login(email, password)
5. On success: redirect to intended page or home
6. On error: display error message and re-enable form

**Authentication State:**
- Check authStore.isAuthenticated on mount
- If already logged in, redirect to home
- Remember intended destination (from query param ?redirect=/...)

**Keyboard Accessibility:**
- Enter key submits form
- Tab navigation between fields
- Escape clears error messages

**Loading States:**
- Disable form inputs while submitting
- Show loading spinner on submit button
- Prevent double submission

### Success Flow
```
1. User enters email: alice@example.com
2. User enters password: alicepass123
3. User clicks "Login" (or presses Enter)
4. Form validates successfully
5. Loading spinner appears
6. API call to POST /api/auth/login/
7. Success response received
8. AuthStore updates user state
9. Brief success message (optional)
10. Redirect to home (/) or intended page
```

### Error Flow
```
1. User enters email: wrong@example.com
2. User enters password: wrongpass
3. User clicks "Login"
4. Form validates (client-side OK)
5. API call to POST /api/auth/login/
6. 401 Unauthorized response
7. Error message displayed: "Invalid email or password"
8. Form re-enabled
9. Email field retains value
10. Password field cleared (security)
```

## Acceptance Criteria

### Component Structure
- [ ] LoginView.vue created in src/views/
- [ ] Uses Vue 3 Composition API (setup script)
- [ ] TypeScript for type safety
- [ ] Tailwind CSS for styling

### Form Implementation
- [ ] Email input with proper type and validation
- [ ] Password input with show/hide toggle
- [ ] Submit button with loading state
- [ ] Registration link to /register
- [ ] Error display area for messages

### Validation
- [ ] Client-side validation for email format
- [ ] Client-side validation for required fields
- [ ] Validation errors displayed inline
- [ ] Form cannot submit if validation fails

### Integration
- [ ] Calls authStore.login() on submission
- [ ] Handles loading state from store
- [ ] Handles error state from store
- [ ] Redirects on successful login
- [ ] Preserves redirect URL from query param

### User Experience
- [ ] Email field auto-focused on load
- [ ] Enter key submits form
- [ ] Password field clears on error
- [ ] Loading spinner during API call
- [ ] Accessible (ARIA labels, roles)
- [ ] Responsive design (mobile-friendly)

### Routing
- [ ] Route registered in router/index.ts
- [ ] Public route (no auth guard)
- [ ] Redirects if already logged in

## Dependencies

**Depends on:**
- `_task/01-user-authentication/02-auth-store.md` (AuthStore implementation)
- `_task/01-user-authentication/03-api-service.md` (API service layer)

**Enables:**
- `_task/01-user-authentication/06-route-guards.md` (Protected routes)
- `_task/01-user-authentication/08-e2e-integration.md` (E2E tests)

## Existing Components Used

### Vue 3 & Ecosystem
- Vue 3 Composition API (`<script setup>`)
- Vue Router (`useRouter`, `useRoute`)
- Pinia store (`useAuthStore`)
- TypeScript

### Styling
- Tailwind CSS utility classes
- Existing color scheme from HomeView/AboutView
- Consistent with existing UI patterns

### Project Infrastructure
- Vite dev server
- TypeScript configuration
- Vitest for testing

## Authorization Rules

### Public Access
- Login page is public (no authentication required)
- Anyone can access /login route

### Post-Login Behavior
- On successful login, redirect to:
  1. Query param redirect URL (if present): /login?redirect=/dashboard → /dashboard
  2. Homepage (/) if no redirect param

### Already Authenticated
- If user is already logged in:
  - Redirect immediately to home
  - Don't show login form

## Tests

### Component Tests (src/views/__tests__/LoginView.spec.ts)

**Test Rendering:**
- `test_login_page_renders_correctly`
  - Mount LoginView
  - Assert title present
  - Assert email input present
  - Assert password input present
  - Assert login button present
  - Assert registration link present

- `test_email_field_auto_focused`
  - Mount component
  - Assert email input has autofocus

**Test Validation:**
- `test_shows_error_for_empty_email`
  - Leave email blank
  - Submit form
  - Assert error: "Email is required"

- `test_shows_error_for_invalid_email`
  - Enter "notanemail"
  - Submit form
  - Assert error: "Please enter a valid email address"

- `test_shows_error_for_empty_password`
  - Leave password blank
  - Submit form
  - Assert error: "Password is required"

- `test_cannot_submit_invalid_form`
  - Enter invalid data
  - Click submit
  - Assert login() not called

**Test Form Submission:**
- `test_successful_login_redirects_to_home`
  - Mock authStore.login() to succeed
  - Enter valid credentials
  - Submit form
  - Assert redirected to /

- `test_successful_login_redirects_to_intended_page`
  - Mock route query: redirect=/dashboard
  - Mock authStore.login() to succeed
  - Submit form
  - Assert redirected to /dashboard

- `test_failed_login_shows_error`
  - Mock authStore.login() to fail with "Invalid credentials"
  - Submit form
  - Assert error displayed
  - Assert form re-enabled

- `test_password_cleared_on_error`
  - Enter password
  - Mock login failure
  - Submit form
  - Assert password field cleared
  - Assert email field retains value

**Test Loading State:**
- `test_form_disabled_while_loading`
  - Mock slow authStore.login()
  - Submit form
  - Assert inputs disabled
  - Assert button shows loading spinner

- `test_prevents_double_submission`
  - Mock slow authStore.login()
  - Submit form
  - Click submit again
  - Assert login() only called once

**Test Show/Hide Password:**
- `test_password_toggle_works`
  - Assert password field type="password"
  - Click toggle button
  - Assert password field type="text"
  - Click toggle again
  - Assert type="password"

**Test Already Logged In:**
- `test_redirects_if_already_authenticated`
  - Mock authStore.isAuthenticated = true
  - Mount LoginView
  - Assert redirected to home

**Test Keyboard Navigation:**
- `test_enter_key_submits_form`
  - Enter credentials
  - Trigger Enter key event
  - Assert form submitted

**Test Accessibility:**
- `test_has_proper_aria_labels`
  - Mount component
  - Assert email input has aria-label
  - Assert password input has aria-label
  - Assert form has role="form"

### Integration Tests (src/views/__tests__/LoginView.integration.spec.ts)

**Test with Real API Service (mocked HTTP):**
- `test_login_with_valid_credentials`
  - Mock HTTP POST /api/auth/login/ → 200 OK
  - Enter valid credentials
  - Submit form
  - Assert auth store updated
  - Assert redirected

- `test_login_with_invalid_credentials`
  - Mock HTTP POST /api/auth/login/ → 401 Unauthorized
  - Submit form
  - Assert error displayed

**Test with AuthStore:**
- `test_authstore_integration`
  - Use real AuthStore (with mocked API)
  - Login flow
  - Assert store state updated correctly

### Test Data Setup
```typescript
import { mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import LoginView from '@/views/LoginView.vue'
import { useAuthStore } from '@/stores/auth'

describe('LoginView', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
  })

  it('submits login form', async () => {
    const wrapper = mount(LoginView)
    const authStore = useAuthStore()

    // Mock login function
    authStore.login = vi.fn().mockResolvedValue()

    // Fill form
    await wrapper.find('[data-test="email-input"]').setValue('test@example.com')
    await wrapper.find('[data-test="password-input"]').setValue('testpass123')

    // Submit
    await wrapper.find('[data-test="login-form"]').trigger('submit')

    // Assert
    expect(authStore.login).toHaveBeenCalledWith('test@example.com', 'testpass123')
  })
})
```

### Coverage Target
- 100% coverage of LoginView component
- All user flows tested
- All error conditions tested

---

## Implementation Notes

### Component Structure (Composition API)
```vue
<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const errors = ref<Record<string, string>>({})

// Redirect if already logged in
if (authStore.isAuthenticated) {
  router.push('/')
}

const handleSubmit = async () => {
  // Validate, call login, handle redirect
}
</script>

<template>
  <!-- Tailwind CSS styled form -->
</template>
```

### Tailwind CSS Styling
- Use consistent color scheme with existing views
- Form inputs: border, padding, focus states
- Button: primary color, hover, disabled states
- Error messages: red text, icon
- Responsive: mobile-first approach

### Password Show/Hide Toggle
```vue
<div class="relative">
  <input
    :type="showPassword ? 'text' : 'password'"
    v-model="password"
  />
  <button
    type="button"
    @click="showPassword = !showPassword"
    class="absolute right-3 top-3"
  >
    <EyeIcon v-if="!showPassword" />
    <EyeSlashIcon v-else />
  </button>
</div>
```

### Redirect Logic
```typescript
const redirectAfterLogin = () => {
  const redirect = route.query.redirect as string || '/'
  router.push(redirect)
}
```

---

## Definition of Done
- [ ] LoginView component implemented
- [ ] All form fields working with validation
- [ ] Integrates with AuthStore
- [ ] Redirects on success
- [ ] Shows errors on failure
- [ ] All unit tests pass (15+ tests)
- [ ] All integration tests pass
- [ ] Test coverage ≥ 80%
- [ ] Accessible (keyboard, screen readers)
- [ ] Responsive design verified
- [ ] Manually tested in browser
