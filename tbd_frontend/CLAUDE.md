# Frontend Tech Stack Overview

## Framework & Language
- **Vue 3.5.22** - Progressive JavaScript framework
- **TypeScript 5.9** - Typed superset of JavaScript
- **Vite 7.1.7** - Next-generation frontend build tool

## State Management & Routing
- **Pinia 3.0.3** - Vue state management (Vuex successor)
- **Vue Router 4.5.1** - Official router for Vue.js

## Test-Driven Development (TDD) Stack

### Testing Framework
- **Vitest 3.2.4** - Vite-native unit testing framework
  - Lightning-fast tests with HMR
  - ESM, TypeScript, JSX support out of the box
  - Compatible with Jest API

### Testing Environment
- **jsdom 27.0.0** - JavaScript implementation of web standards
- **happy-dom 17.6.1** - Alternative lighter DOM implementation

### Testing Libraries
- **@vue/test-utils 2.4.6** - Official Vue testing utilities
- **@testing-library/vue 8.1.0** - Vue Testing Library for user-centric tests
- **@testing-library/user-event 14.6.1** - User interaction simulation
- **@testing-library/jest-dom 6.9.1** - Custom DOM matchers

### Code Coverage
- **@vitest/coverage-v8 3.2.4** - V8 coverage provider for Vitest
  - Reports: text, JSON, HTML, LCOV
  - Excludes: specs, config files, type definitions, mock data

### API Mocking
- **MSW (Mock Service Worker) 2.11.3** - API mocking library
  - Intercepts requests at network level
  - Same mock definitions for browser and Node.js

### Development Tools
- **@vitest/ui 3.2.4** - Beautiful UI for Vitest tests

## Testing Configuration

### vitest.config.ts
- Environment: jsdom
- Globals enabled for Jest-like API
- Coverage provider: v8
- Setup file: `src/test/setup.ts`

### Test Utilities
- **src/test/setup.ts** - Global test setup and cleanup
- **src/test/utils.ts** - Custom render functions with providers

## Code Quality Tools

### Linting & Formatting
- **ESLint 9.33** - Pluggable linting utility
  - Vue plugin
  - TypeScript config
  - Prettier integration
- **Prettier 3.6.2** - Opinionated code formatter

### Type Checking
- **vue-tsc 3.1.0** - Vue TypeScript compiler
- **@tsconfig/node22** - Node.js 22 TypeScript config base

### Development Experience
- **vite-plugin-vue-devtools 8.0.2** - Vue DevTools integration

## TDD Workflow

### Running Tests
```bash
# Run tests in watch mode (default)
npm test

# Run all tests once
npm run test:unit

# Run with UI
npm run test:ui

# Run with coverage
npm run test:coverage
```

### Test Scripts
- `test` - Run tests in watch mode
- `test:unit` - Run unit tests
- `test:ui` - Open Vitest UI dashboard
- `test:coverage` - Generate coverage report

### TDD Best Practices

1. **Red-Green-Refactor Cycle**
   ```typescript
   // 1. RED - Write failing test
   describe('Counter', () => {
     it('increments count when button clicked', async () => {
       const wrapper = renderWithProviders(Counter)
       const button = wrapper.getByRole('button', { name: /increment/i })

       await userEvent.click(button)

       expect(wrapper.getByText('Count: 1')).toBeInTheDocument()
     })
   })

   // 2. GREEN - Implement minimal code to pass
   // 3. REFACTOR - Improve code while keeping tests green
   ```

2. **Test Organization**
   - Component tests: `ComponentName.spec.ts`
   - Store tests: `storeName.spec.ts`
   - Utility tests: `utilName.spec.ts`
   - Integration tests: `featureName.integration.spec.ts`

3. **Testing Library Principles**
   - Test user behavior, not implementation
   - Query by accessibility roles
   - Use `userEvent` for realistic interactions
   - Avoid testing internal state

4. **Custom Render Utility**
   ```typescript
   import { renderWithProviders } from '@/test/utils'

   // Automatically includes Pinia and Router
   const wrapper = renderWithProviders(MyComponent, {
     props: { /* ... */ },
     global: { /* additional config */ }
   })
   ```

5. **API Mocking with MSW**
   ```typescript
   // Define handlers
   import { http, HttpResponse } from 'msw'

   export const handlers = [
     http.get('/api/users', () => {
       return HttpResponse.json([{ id: 1, name: 'John' }])
     })
   ]

   // Setup in test
   import { setupServer } from 'msw/node'
   const server = setupServer(...handlers)

   beforeAll(() => server.listen())
   afterEach(() => server.resetHandlers())
   afterAll(() => server.close())
   ```

## Project Structure
```
tbd_frontend/
├── src/
│   ├── assets/         # Static assets
│   ├── components/     # Vue components
│   ├── router/         # Vue Router configuration
│   ├── stores/         # Pinia stores
│   ├── views/          # Page components
│   ├── test/           # Test utilities
│   │   ├── setup.ts    # Global test setup
│   │   └── utils.ts    # Custom render functions
│   ├── App.vue         # Root component
│   └── main.ts         # Application entry point
├── public/             # Public static assets
├── vitest.config.ts    # Vitest configuration
├── vite.config.ts      # Vite configuration
├── tsconfig.json       # TypeScript configuration
└── package.json        # Dependencies and scripts
```

## Development Commands
```bash
# Install dependencies
npm install

# Run dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Type checking
npm run type-check

# Linting
npm run lint

# Format code
npm run format

# Run tests
npm test

# Run tests with UI
npm run test:ui

# Generate coverage
npm run test:coverage
```

## TDD Development Workflow Example
```bash
# 1. Write a failing test
# UserProfile.spec.ts
import { describe, it, expect } from 'vitest'
import { renderWithProviders } from '@/test/utils'
import UserProfile from '@/components/UserProfile.vue'

describe('UserProfile', () => {
  it('displays user name', () => {
    const { getByText } = renderWithProviders(UserProfile, {
      props: { user: { name: 'John Doe' } }
    })
    expect(getByText('John Doe')).toBeInTheDocument()  // FAILS
  })
})

# 2. Run test (should fail - RED)
npm test UserProfile.spec.ts

# 3. Implement minimal code (GREEN)
# UserProfile.vue
<template>
  <div>{{ user.name }}</div>
</template>

<script setup lang="ts">
defineProps<{ user: { name: string } }>()
</script>

# 4. Run test again (should pass - GREEN)
npm test UserProfile.spec.ts

# 5. Refactor while keeping tests green
# Add styles, extract logic, etc.
```

## Coverage Reports
```bash
# Generate and view coverage
npm run test:coverage
open coverage/index.html
```

## TypeScript Configuration
- **tsconfig.json** - Base TypeScript config
- **tsconfig.app.json** - App-specific config
- **tsconfig.node.json** - Node/Vite config
- **tsconfig.vitest.json** - Vitest test config

## Best Practices Summary
✅ Write tests before implementation (TDD)
✅ Test user behavior, not implementation details
✅ Use Testing Library queries (getByRole, getByText)
✅ Mock external APIs with MSW
✅ Maintain >80% code coverage
✅ Use TypeScript for type safety
✅ Follow Vue 3 Composition API patterns
✅ Keep components small and testable
✅ Use Pinia for shared state
✅ Leverage Vite's fast HMR during development
