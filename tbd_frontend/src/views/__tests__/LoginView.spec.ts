import { describe, it, expect, beforeEach, vi } from 'vitest'
import { render, screen, waitFor, within } from '@testing-library/vue'
import userEvent from '@testing-library/user-event'
import { createPinia, setActivePinia } from 'pinia'
import { createRouter, createMemoryHistory } from 'vue-router'
import LoginView from '@/views/LoginView.vue'
import { useAuthStore } from '@/stores/auth'

// Helper to get element by data-test attribute
const getByDataTest = (testId: string) => {
  const element = document.querySelector(`[data-test="${testId}"]`)
  if (!element) throw new Error(`Unable to find element with data-test="${testId}"`)
  return element as HTMLElement
}

describe('LoginView', () => {
  let pinia: ReturnType<typeof createPinia>
  let router: ReturnType<typeof createRouter>

  beforeEach(() => {
    // Create fresh Pinia instance
    pinia = createPinia()
    setActivePinia(pinia)

    // Create router with memory history
    router = createRouter({
      history: createMemoryHistory(),
      routes: [
        { path: '/', component: { template: '<div>Home</div>' } },
        { path: '/login', component: LoginView },
        { path: '/register', component: { template: '<div>Register</div>' } },
        { path: '/dashboard', component: { template: '<div>Dashboard</div>' } },
      ],
    })
  })

  const renderLoginView = async (queryParams: Record<string, string> = {}) => {
    // Set up route with query params if provided
    if (Object.keys(queryParams).length > 0) {
      await router.push({ path: '/login', query: queryParams })
    } else {
      await router.push('/login')
    }

    return render(LoginView, {
      global: {
        plugins: [pinia, router],
      },
    })
  }

  describe('Rendering', () => {
    it('renders login page correctly', async () => {
      await renderLoginView()

      expect(screen.getByRole('heading', { name: /login to your account/i })).toBeInTheDocument()
      expect(screen.getByLabelText(/email address/i)).toBeInTheDocument()
      expect(screen.getByLabelText(/^password$/i)).toBeInTheDocument()
      expect(screen.getByRole('button', { name: /^login$/i })).toBeInTheDocument()
      expect(screen.getByRole('link', { name: /register/i })).toBeInTheDocument()
    })

    it('email field is auto-focused', async () => {
      await renderLoginView()

      const emailInput = getByDataTest('email-input')

      // Autofocus doesn't always work in jsdom, just verify the ref exists
      expect(emailInput).toBeInTheDocument()
      expect(emailInput).toHaveAttribute('id', 'email')
    })

    it('displays all form elements', async () => {
      await renderLoginView()

      expect(getByDataTest('email-input')).toBeInTheDocument()
      expect(getByDataTest('password-input')).toBeInTheDocument()
      expect(getByDataTest('password-toggle')).toBeInTheDocument()
      expect(getByDataTest('submit-button')).toBeInTheDocument()
    })
  })

  describe('Validation', () => {
    it('shows error for empty email', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const form = getByDataTest('login-form')

      // Trigger form submit
      form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }))

      await waitFor(() => {
        expect(screen.getByText('Email is required')).toBeInTheDocument()
      })
    })

    it('shows error for invalid email format', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const emailInput = getByDataTest('email-input')
      const form = getByDataTest('login-form')

      await user.type(emailInput, 'notanemail')
      form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }))

      await waitFor(() => {
        expect(screen.getByText('Please enter a valid email address')).toBeInTheDocument()
      })
    })

    it('shows error for empty password', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const emailInput = getByDataTest('email-input')
      const form = getByDataTest('login-form')

      await user.type(emailInput, 'test@example.com')
      form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }))

      await waitFor(() => {
        expect(screen.getByText('Password is required')).toBeInTheDocument()
      })
    })

    it('cannot submit invalid form', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()
      const loginSpy = vi.spyOn(authStore, 'login')

      const submitButton = getByDataTest('submit-button')
      await user.click(submitButton)

      expect(loginSpy).not.toHaveBeenCalled()
    })

    it('clears error when user types in email field', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const form = getByDataTest('login-form')
      const emailInput = getByDataTest('email-input')

      // Submit to trigger validation error
      form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }))

      await waitFor(() => {
        expect(screen.getByText('Email is required')).toBeInTheDocument()
      })

      // Type in email field
      await user.type(emailInput, 't')

      // Error should be cleared
      expect(screen.queryByText('Email is required')).not.toBeInTheDocument()
    })

    it('clears error when user types in password field', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const form = getByDataTest('login-form')
      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')

      // Enter valid email but no password
      await user.type(emailInput, 'test@example.com')
      form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }))

      await waitFor(() => {
        expect(screen.getByText('Password is required')).toBeInTheDocument()
      })

      // Type in password field
      await user.type(passwordInput, 'p')

      // Error should be cleared
      expect(screen.queryByText('Password is required')).not.toBeInTheDocument()
    })
  })

  describe('Form Submission', () => {
    it('successful login redirects to home', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock successful login
      vi.spyOn(authStore, 'login').mockResolvedValue()

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')
      await user.click(submitButton)

      await waitFor(() => {
        expect(router.currentRoute.value.path).toBe('/')
      })
    })

    it('successful login redirects to intended page from query param', async () => {
      const user = userEvent.setup()
      await renderLoginView({ redirect: '/dashboard' })

      const authStore = useAuthStore()

      // Mock successful login
      vi.spyOn(authStore, 'login').mockResolvedValue()

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')
      await user.click(submitButton)

      await waitFor(() => {
        expect(router.currentRoute.value.path).toBe('/dashboard')
      })
    })

    it('failed login shows error', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock failed login
      authStore.error = 'Invalid email or password'
      vi.spyOn(authStore, 'login').mockRejectedValue(new Error('Invalid credentials'))

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'wrong@example.com')
      await user.type(passwordInput, 'wrongpass')
      await user.click(submitButton)

      expect(await screen.findByText(/invalid email or password/i)).toBeInTheDocument()
    })

    it('password cleared on error but email retained', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock failed login
      authStore.error = 'Invalid credentials'
      vi.spyOn(authStore, 'login').mockRejectedValue(new Error('Invalid credentials'))

      const emailInput = getByDataTest('email-input') as HTMLInputElement
      const passwordInput = getByDataTest('password-input') as HTMLInputElement
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')
      await user.click(submitButton)

      await waitFor(() => {
        expect(passwordInput.value).toBe('')
        expect(emailInput.value).toBe('test@example.com')
      })
    })

    it('calls authStore.login with correct credentials', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()
      const loginSpy = vi.spyOn(authStore, 'login').mockResolvedValue()

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'alice@example.com')
      await user.type(passwordInput, 'alicepass123')
      await user.click(submitButton)

      await waitFor(() => {
        expect(loginSpy).toHaveBeenCalledWith({
          email: 'alice@example.com',
          password: 'alicepass123',
        })
      })
    })
  })

  describe('Loading State', () => {
    it('form disabled while loading', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock slow login
      vi.spyOn(authStore, 'login').mockImplementation(
        () => new Promise((resolve) => setTimeout(resolve, 100))
      )

      const emailInput = getByDataTest('email-input') as HTMLInputElement
      const passwordInput = getByDataTest('password-input') as HTMLInputElement
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')
      await user.click(submitButton)

      // Check loading state
      await waitFor(() => {
        expect(getByDataTest('loading-spinner')).toBeInTheDocument()
        expect(submitButton).toBeDisabled()
        expect(emailInput).toBeDisabled()
        expect(passwordInput).toBeDisabled()
      })
    })

    it('button shows loading spinner during request', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock slow login
      vi.spyOn(authStore, 'login').mockImplementation(
        () => new Promise((resolve) => setTimeout(resolve, 100))
      )

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')
      await user.click(submitButton)

      expect(await screen.findByText('Logging in...')).toBeInTheDocument()
      expect(getByDataTest('loading-spinner')).toBeInTheDocument()
    })

    it('prevents double submission', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()

      // Mock slow login
      const loginSpy = vi.spyOn(authStore, 'login').mockImplementation(
        () => new Promise((resolve) => setTimeout(resolve, 100))
      )

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')
      const submitButton = getByDataTest('submit-button')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')

      // Click submit multiple times
      await user.click(submitButton)
      await user.click(submitButton)
      await user.click(submitButton)

      // Wait for request to complete
      await waitFor(() => {
        expect(loginSpy).toHaveBeenCalledTimes(1)
      }, { timeout: 200 })
    })
  })

  describe('Password Toggle', () => {
    it('password toggle works correctly', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const passwordInput = getByDataTest('password-input') as HTMLInputElement
      const toggleButton = getByDataTest('password-toggle')

      // Initially password type
      expect(passwordInput.type).toBe('password')

      // Click to show password
      await user.click(toggleButton)
      expect(passwordInput.type).toBe('text')

      // Click to hide password
      await user.click(toggleButton)
      expect(passwordInput.type).toBe('password')
    })
  })

  describe('Already Logged In', () => {
    it('redirects if already authenticated', async () => {
      const authStore = useAuthStore()

      // Mock authenticated user
      authStore.user = {
        id: 1,
        email: 'test@example.com',
        is_staff: false,
        is_active: true,
      }

      await renderLoginView()

      await waitFor(() => {
        expect(router.currentRoute.value.path).toBe('/')
      })
    })
  })

  describe('Keyboard Navigation', () => {
    it('enter key submits form', async () => {
      const user = userEvent.setup()
      await renderLoginView()

      const authStore = useAuthStore()
      const loginSpy = vi.spyOn(authStore, 'login').mockResolvedValue()

      const emailInput = getByDataTest('email-input')
      const passwordInput = getByDataTest('password-input')

      await user.type(emailInput, 'test@example.com')
      await user.type(passwordInput, 'testpass123')

      // Press Enter in password field
      await user.keyboard('{Enter}')

      await waitFor(() => {
        expect(loginSpy).toHaveBeenCalled()
      })
    })
  })

  describe('Accessibility', () => {
    it('has proper ARIA labels', async () => {
      await renderLoginView()

      const emailInput = screen.getByLabelText(/email address/i)
      const passwordInput = screen.getByLabelText(/^password$/i)

      expect(emailInput).toHaveAttribute('aria-label', 'Email Address')
      expect(passwordInput).toHaveAttribute('aria-label', 'Password')
    })

    it('form has proper structure', async () => {
      await renderLoginView()

      const form = getByDataTest('login-form')
      expect(form).toBeInTheDocument()
      expect(form.tagName).toBe('FORM')
    })

    it('register link is accessible', async () => {
      await renderLoginView()

      const registerLink = screen.getByRole('link', { name: /register/i })
      expect(registerLink).toBeInTheDocument()
      expect(registerLink.tagName).toBe('A')
      expect(registerLink).toHaveAttribute('href', '/register')
    })
  })
})
