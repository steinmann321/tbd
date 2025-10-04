import { test as base, expect } from '@playwright/test'

/**
 * E2E Test Setup and Fixtures
 *
 * Provides test fixtures and setup/teardown logic for E2E tests
 */

/**
 * Custom test fixture that extends base Playwright test
 * Can be extended with custom fixtures in the future
 */
export const test = base.extend({
  // Add custom fixtures here if needed
})

export { expect }
