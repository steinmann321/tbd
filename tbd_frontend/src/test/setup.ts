import '@testing-library/jest-dom'
import { beforeAll, afterEach, afterAll } from 'vitest'
import { cleanup } from '@testing-library/vue'

// Cleanup after each test
afterEach(() => {
  cleanup()
})

// Optional: Setup MSW for API mocking
// import { setupServer } from 'msw/node'
// import { handlers } from './mocks/handlers'
//
// const server = setupServer(...handlers)
//
// beforeAll(() => server.listen({ onUnhandledRequest: 'error' }))
// afterEach(() => server.resetHandlers())
// afterAll(() => server.close())
