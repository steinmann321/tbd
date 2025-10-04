import { type Page } from '@playwright/test'

/**
 * E2E Test Helpers
 *
 * Utility functions for common test operations
 */

/**
 * Generate a unique email for testing
 * Uses timestamp to ensure uniqueness across test runs
 */
export function generateTestEmail(): string {
  const timestamp = Date.now()
  return `test.user.${timestamp}@example.com`
}

/**
 * Generate test user credentials
 */
export interface TestUser {
  email: string
  password: string
  firstName?: string
  lastName?: string
}

export function generateTestUser(overrides?: Partial<TestUser>): TestUser {
  return {
    email: generateTestEmail(),
    password: 'Test123456!',
    firstName: 'Test',
    lastName: 'User',
    ...overrides,
  }
}

/**
 * Fill in the registration form
 */
export async function fillRegistrationForm(
  page: Page,
  user: TestUser,
): Promise<void> {
  // Wait for page to be ready
  await page.waitForLoadState('networkidle')

  await page.getByLabel('Email Address', { exact: true }).fill(user.email)

  if (user.firstName) {
    await page.getByLabel('First Name').fill(user.firstName)
  }

  if (user.lastName) {
    await page.getByLabel('Last Name').fill(user.lastName)
  }

  await page.getByLabel('Password', { exact: true }).fill(user.password)
  await page.getByLabel('Confirm Password').fill(user.password)
}

/**
 * Fill in the login form
 */
export async function fillLoginForm(
  page: Page,
  email: string,
  password: string,
): Promise<void> {
  await page.getByLabel('Email Address', { exact: true }).fill(email)
  await page.getByLabel('Password', { exact: true }).fill(password)
}

/**
 * Wait for navigation to complete
 */
export async function waitForNavigation(page: Page, url: string): Promise<void> {
  await page.waitForURL(url, { timeout: 10000 })
}

/**
 * Check if user is authenticated by verifying navigation presence
 */
export async function isAuthenticated(page: Page): Promise<boolean> {
  try {
    const logoutButton = page.getByTestId('logout-button')
    return await logoutButton.isVisible({ timeout: 2000 })
  } catch {
    return false
  }
}

/**
 * Logout the current user
 */
export async function logout(page: Page): Promise<void> {
  const logoutButton = page.getByTestId('logout-button')
  await logoutButton.click()
  await waitForNavigation(page, '/login')
}

/**
 * Register a new user via the UI
 */
export async function registerUser(page: Page, user: TestUser): Promise<void> {
  await page.goto('/register')
  await fillRegistrationForm(page, user)
  // Scroll to bottom to ensure submit button is visible
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
  const submitButton = page.getByTestId('submit-button')
  await submitButton.click()
}

/**
 * Login a user via the UI
 */
export async function loginUser(
  page: Page,
  email: string,
  password: string,
): Promise<void> {
  await page.goto('/login')
  await fillLoginForm(page, email, password)
  // Scroll to bottom to ensure submit button is visible
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight))
  const submitButton = page.getByTestId('submit-button')
  await submitButton.click()
}
