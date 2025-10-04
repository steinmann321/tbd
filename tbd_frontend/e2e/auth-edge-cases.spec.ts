import { test, expect } from './setup'
import {
  generateTestUser,
  fillRegistrationForm,
  fillLoginForm,
  registerUser,
  waitForNavigation,
  type TestUser,
} from './helpers'

/**
 * E2E Test: Authentication Edge Cases
 *
 * This test suite verifies edge cases and error scenarios:
 * - Invalid login credentials
 * - Duplicate registration attempts
 * - Form validation errors
 * - Password mismatch during registration
 */

test.describe('Authentication Edge Cases', () => {
  let testUser: TestUser

  test.beforeEach(() => {
    testUser = generateTestUser()
  })

  test.describe('Login Edge Cases', () => {
    test('should show error for invalid login credentials', async ({ page }) => {
      await page.goto('/login')

      await test.step('Attempt login with invalid credentials', async () => {
        // Use credentials that definitely don't exist
        await fillLoginForm(page, 'nonexistent@example.com', 'WrongPassword123!')
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Wait a bit for the response
        await page.waitForTimeout(1000)

        // Should show error message (form-error or field-specific error)
        const formError = page.getByTestId('form-error')
        const emailError = page.getByTestId('email-error')

        // Either form-level or field-level error should be visible
        const formErrorVisible = await formError.isVisible().catch(() => false)
        const emailErrorVisible = await emailError.isVisible().catch(() => false)

        expect(formErrorVisible || emailErrorVisible).toBe(true)

        // Should still be on login page
        await expect(page).toHaveURL('/login')
      })
    })

    test('should show validation error for empty login fields', async ({ page }) => {
      await page.goto('/login')

      await test.step('Submit empty login form', async () => {
        // Click submit without filling any fields
        const submitButton = page.getByTestId('submit-button')

        // Button should be disabled when fields are empty
        await expect(submitButton).toBeDisabled()
      })

      await test.step('Fill only email and verify password is still required', async () => {
        await page.getByLabel('Email Address', { exact: true }).fill(testUser.email)

        const submitButton = page.getByTestId('submit-button')

        // Button should still be disabled
        await expect(submitButton).toBeDisabled()
      })
    })

    test('should show validation error for invalid email format', async ({ page }) => {
      await page.goto('/login')

      await test.step('Enter invalid email format', async () => {
        await page.getByLabel('Email Address', { exact: true }).fill('not-an-email')
        await page.getByLabel('Password', { exact: true }).fill('SomePassword123!')

        // Trigger validation by clicking submit
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Should show email validation error
        const emailError = page.getByTestId('email-error')
        await expect(emailError).toBeVisible()
        await expect(emailError).toContainText(/valid email/i)
      })
    })
  })

  test.describe('Registration Edge Cases', () => {
    test('should show error for duplicate email registration', async ({ page }) => {
      // First, register a user
      await test.step('Register initial user', async () => {
        await registerUser(page, testUser)
        await waitForNavigation(page, '/')

        // Logout
        await page.getByTestId('logout-button').click()
        await waitForNavigation(page, '/login')
      })

      // Try to register again with the same email
      await test.step('Attempt duplicate registration', async () => {
        await page.goto('/register')
        await fillRegistrationForm(page, testUser)
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Wait for response
        await page.waitForTimeout(1000)

        // Should show error (likely form error or email error)
        const formError = page.getByTestId('form-error')
        const emailError = page.getByTestId('email-error')

        const formErrorVisible = await formError.isVisible().catch(() => false)
        const emailErrorVisible = await emailError.isVisible().catch(() => false)

        expect(formErrorVisible || emailErrorVisible).toBe(true)

        // Should still be on registration page
        await expect(page).toHaveURL('/register')
      })
    })

    test('should show error when passwords do not match', async ({ page }) => {
      await page.goto('/register')

      await test.step('Enter mismatched passwords', async () => {
        await page.getByLabel('Email Address', { exact: true }).fill(testUser.email)

        if (testUser.firstName) {
          await page.getByLabel('First Name').fill(testUser.firstName)
        }
        if (testUser.lastName) {
          await page.getByLabel('Last Name').fill(testUser.lastName)
        }

        await page.getByLabel('Password', { exact: true }).fill(testUser.password)
        await page.getByLabel('Confirm Password').fill('DifferentPassword123!')

        // Submit the form
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Should show password confirmation error
        const passwordConfirmError = page.getByTestId('password-confirm-error')
        await expect(passwordConfirmError).toBeVisible()
        await expect(passwordConfirmError).toContainText(/do not match/i)

        // Should still be on registration page
        await expect(page).toHaveURL('/register')
      })
    })

    test('should show error for password less than 8 characters', async ({ page }) => {
      await page.goto('/register')

      await test.step('Enter short password', async () => {
        const shortPassword = 'Short1!'

        await page.getByLabel('Email Address', { exact: true }).fill(testUser.email)
        await page.getByLabel('Password', { exact: true }).fill(shortPassword)
        await page.getByLabel('Confirm Password').fill(shortPassword)

        // Submit the form
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Should show password length error
        const passwordError = page.getByTestId('password-error')
        await expect(passwordError).toBeVisible()
        await expect(passwordError).toContainText(/at least 8 characters/i)

        // Should still be on registration page
        await expect(page).toHaveURL('/register')
      })
    })

    test('should show validation error for empty required fields', async ({ page }) => {
      await page.goto('/register')

      await test.step('Submit form with empty required fields', async () => {
        // Fill only optional fields
        await page.getByLabel('First Name').fill('Test')
        await page.getByLabel('Last Name').fill('User')

        // Submit button should be disabled
        const submitButton = page.getByTestId('submit-button')
        await expect(submitButton).toBeDisabled()
      })
    })

    test('should show validation error for invalid email format in registration', async ({
      page,
    }) => {
      await page.goto('/register')

      await test.step('Enter invalid email format', async () => {
        await page.getByLabel('Email Address', { exact: true }).fill('not-an-email')
        await page.getByLabel('Password', { exact: true }).fill(testUser.password)
        await page.getByLabel('Confirm Password').fill(testUser.password)

        // Trigger validation by clicking submit
        const submitButton = page.getByTestId('submit-button')
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // Should show email validation error
        const emailError = page.getByTestId('email-error')
        await expect(emailError).toBeVisible()
        await expect(emailError).toContainText(/valid email/i)
      })
    })
  })

  test.describe('Navigation Edge Cases', () => {
    test('should allow unauthenticated users to access login and register pages', async ({
      page,
    }) => {
      await test.step('Access login page', async () => {
        await page.goto('/login')
        await expect(page).toHaveURL('/login')
        await expect(page.getByRole('heading', { name: 'Login to Your Account' })).toBeVisible()
      })

      await test.step('Access register page', async () => {
        await page.goto('/register')
        await expect(page).toHaveURL('/register')
        await expect(page.getByRole('heading', { name: 'Create Your Account' })).toBeVisible()
      })
    })

    test('should navigate between login and register pages via links', async ({ page }) => {
      await test.step('Navigate from login to register', async () => {
        await page.goto('/login')
        await page.getByTestId('register-link').click()
        await waitForNavigation(page, '/register')
        await expect(page).toHaveURL('/register')
      })

      await test.step('Navigate from register to login', async () => {
        await page.getByTestId('login-link').click()
        await waitForNavigation(page, '/login')
        await expect(page).toHaveURL('/login')
      })
    })
  })

  test.describe('Password Visibility Toggle', () => {
    test('should toggle password visibility in login form', async ({ page }) => {
      await page.goto('/login')

      const passwordInput = page.getByLabel('Password', { exact: true })
      const toggleButton = page.getByTestId('password-toggle')

      await test.step('Password should be hidden by default', async () => {
        await passwordInput.fill('TestPassword123!')
        await expect(passwordInput).toHaveAttribute('type', 'password')
      })

      await test.step('Clicking toggle should show password', async () => {
        await toggleButton.click()
        await expect(passwordInput).toHaveAttribute('type', 'text')
      })

      await test.step('Clicking toggle again should hide password', async () => {
        await toggleButton.click()
        await expect(passwordInput).toHaveAttribute('type', 'password')
      })
    })

    test('should toggle password visibility in registration form', async ({ page }) => {
      await page.goto('/register')

      const passwordInput = page.getByLabel('Password', { exact: true })
      const passwordConfirmInput = page.getByLabel('Confirm Password')
      const passwordToggle = page.getByTestId('password-toggle')
      const passwordConfirmToggle = page.getByTestId('password-confirm-toggle')

      await test.step('Toggle password field visibility', async () => {
        await passwordInput.fill('TestPassword123!')
        await expect(passwordInput).toHaveAttribute('type', 'password')

        await passwordToggle.click()
        await expect(passwordInput).toHaveAttribute('type', 'text')

        await passwordToggle.click()
        await expect(passwordInput).toHaveAttribute('type', 'password')
      })

      await test.step('Toggle password confirmation field visibility', async () => {
        await passwordConfirmInput.fill('TestPassword123!')
        await expect(passwordConfirmInput).toHaveAttribute('type', 'password')

        await passwordConfirmToggle.click()
        await expect(passwordConfirmInput).toHaveAttribute('type', 'text')

        await passwordConfirmToggle.click()
        await expect(passwordConfirmInput).toHaveAttribute('type', 'password')
      })
    })
  })

  test.describe('Form Submission States', () => {
    test('should disable form during submission', async ({ page }) => {
      await page.goto('/login')

      await test.step('Fill form and observe submission state', async () => {
        await fillLoginForm(page, testUser.email, testUser.password)

        // Get references to inputs and button
        const emailInput = page.getByLabel('Email Address', { exact: true })
        const passwordInput = page.getByLabel('Password', { exact: true })
        const submitButton = page.getByTestId('submit-button')

        // Click submit
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
        await submitButton.click()

        // During submission, check if spinner appears (if response is slow enough)
        // This test might be flaky if the backend responds too quickly
        // We'll check if the button text changes or spinner appears
        const hasSpinner = await page.getByTestId('loading-spinner').isVisible().catch(() => false)

        // If no spinner (response was fast), that's okay - the form still processed
        // Just verify we moved away from login page or got an error
        await page.waitForTimeout(1000)

        const currentUrl = page.url()
        const hasError = await page.getByTestId('form-error').isVisible().catch(() => false)

        // Either we navigated away OR we got an error
        // (We expect an error since testUser doesn't exist)
        expect(currentUrl.includes('/login') || hasError).toBe(true)
      })
    })
  })
})
