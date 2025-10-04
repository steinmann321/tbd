import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api, { type ApiError } from '@/services/api'

/**
 * User interface based on Django backend user model
 */
export interface User {
  id: number
  email: string
  first_name?: string
  last_name?: string
  is_staff: boolean
  is_active: boolean
}

/**
 * Registration data interface
 */
export interface RegisterData {
  email: string
  password: string
  password_confirm: string
  first_name?: string
  last_name?: string
}

/**
 * Login data interface
 */
export interface LoginData {
  email: string
  password: string
}

/**
 * Auth response from backend
 */
interface AuthResponse {
  user: User
  message?: string
}

/**
 * Authentication Store
 *
 * Manages user authentication state and operations using session-based auth.
 * Communicates with Django backend auth endpoints.
 */
export const useAuthStore = defineStore('auth', () => {
  // State
  const user = ref<User | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  // Getters
  const isAuthenticated = computed(() => user.value !== null)
  const currentUser = computed(() => user.value)
  const isStaff = computed(() => user.value?.is_staff || false)

  /**
   * Register a new user
   *
   * @param data Registration data
   * @throws {ApiError} If registration fails
   */
  async function register(data: RegisterData): Promise<void> {
    loading.value = true
    error.value = null

    try {
      const response = await api.post<AuthResponse>('/api/auth/register/', data)

      if (response.user) {
        user.value = response.user
      }
    } catch (err) {
      const apiError = err as ApiError
      error.value = apiError.message

      // Format validation errors if present
      if (apiError.errors) {
        const errorMessages = Object.entries(apiError.errors)
          .map(([field, messages]) => `${field}: ${messages.join(', ')}`)
          .join('; ')
        error.value = errorMessages || apiError.message
      }

      throw err
    } finally {
      loading.value = false
    }
  }

  /**
   * Login user
   *
   * @param data Login credentials
   * @throws {ApiError} If login fails
   */
  async function login(data: LoginData): Promise<void> {
    loading.value = true
    error.value = null

    try {
      const response = await api.post<AuthResponse>('/api/auth/login/', data)

      if (response.user) {
        user.value = response.user
      }
    } catch (err) {
      const apiError = err as ApiError
      error.value = apiError.message

      // Format validation errors if present
      if (apiError.errors) {
        const errorMessages = Object.entries(apiError.errors)
          .map(([field, messages]) => `${field}: ${messages.join(', ')}`)
          .join('; ')
        error.value = errorMessages || apiError.message
      }

      throw err
    } finally {
      loading.value = false
    }
  }

  /**
   * Logout current user
   *
   * @throws {ApiError} If logout fails
   */
  async function logout(): Promise<void> {
    loading.value = true
    error.value = null

    try {
      await api.post('/api/auth/logout/')
      user.value = null
    } catch (err) {
      const apiError = err as ApiError
      error.value = apiError.message

      // Still clear user state even if logout request fails
      user.value = null

      throw err
    } finally {
      loading.value = false
    }
  }

  /**
   * Check if user is authenticated by verifying session
   * Useful for checking auth status on app initialization
   *
   * @throws {ApiError} If check fails
   */
  async function checkAuth(): Promise<void> {
    loading.value = true
    error.value = null

    try {
      const response = await api.get<AuthResponse>('/api/auth/me/')

      if (response.user) {
        user.value = response.user
      } else {
        user.value = null
      }
    } catch (err) {
      const apiError = err as ApiError

      // If 401, user is not authenticated - this is not an error
      if (apiError.status === 401) {
        user.value = null
      } else {
        error.value = apiError.message
        throw err
      }
    } finally {
      loading.value = false
    }
  }

  /**
   * Clear error state
   */
  function clearError(): void {
    error.value = null
  }

  /**
   * Clear all auth state (useful for testing or manual state reset)
   */
  function clearAuth(): void {
    user.value = null
    loading.value = false
    error.value = null
  }

  return {
    // State
    user,
    loading,
    error,

    // Getters
    isAuthenticated,
    currentUser,
    isStaff,

    // Actions
    register,
    login,
    logout,
    checkAuth,
    clearError,
    clearAuth,
  }
})
