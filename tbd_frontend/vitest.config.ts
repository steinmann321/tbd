import { fileURLToPath } from 'node:url'
import { mergeConfig, defineConfig, configDefaults } from 'vitest/config'
import viteConfig from './vite.config'

export default mergeConfig(
  viteConfig,
  defineConfig({
    test: {
      environment: 'happy-dom',
      exclude: [...configDefaults.exclude, 'e2e/**', '**/node_modules/**'],
      root: fileURLToPath(new URL('./', import.meta.url)),
      coverage: {
        provider: 'v8',
        reporter: ['text', 'json', 'html', 'lcov'],
        exclude: [
          'node_modules/**',
          'src/**/*.spec.ts',
          'src/**/*.test.ts',
          '**/*.d.ts',
          '**/*.config.*',
          '**/mockData/**',
          '**/types/**',
        ],
      },
      globals: true,
      setupFiles: ['./src/test/setup.ts'],
    },
  }),
)
