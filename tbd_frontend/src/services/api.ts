import axios, { type AxiosInstance, type AxiosRequestConfig, type AxiosResponse } from 'axios'

/**
 * API Service Configuration
 *
 * Centralized HTTP client for all API communication with the Django backend.
 * - Development: API at http://localhost:8000
 * - Production: Same origin (relative URLs)
 * - Session-based authentication with CSRF protection
 */

// TypeScript interfaces for common request/response types
export interface ApiError {
  message: string
  status: number
  errors?: Record<string, string[]>
}

export interface PaginatedResponse<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}

/**
 * Get CSRF token from cookie
 */
function getCsrfToken(): string | null {
  const name = 'csrftoken'
  const cookies = document.cookie.split(';')

  for (let i = 0; i < cookies.length; i++) {
    const cookie = cookies[i]?.trim()
    if (cookie && cookie.startsWith(name + '=')) {
      return decodeURIComponent(cookie.substring(name.length + 1))
    }
  }
  return null
}

/**
 * Base API client instance
 */
const apiClient: AxiosInstance = axios.create({
  baseURL: import.meta.env.DEV ? 'http://localhost:8000' : '',
  withCredentials: true, // Include cookies for session-based auth
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  },
  timeout: 30000, // 30 second timeout
})

/**
 * Request interceptor - Add CSRF token to requests
 */
apiClient.interceptors.request.use(
  (config) => {
    // Add CSRF token for state-changing requests
    if (config.method && ['post', 'put', 'patch', 'delete'].includes(config.method.toLowerCase())) {
      const csrfToken = getCsrfToken()
      if (csrfToken) {
        config.headers['X-CSRFToken'] = csrfToken
      }
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

/**
 * Response interceptor - Handle common errors
 */
apiClient.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    // Handle different error scenarios
    const apiError: ApiError = {
      message: 'An unexpected error occurred',
      status: error.response?.status || 500,
    }

    if (error.response) {
      // Server responded with error status
      const { status, data } = error.response

      switch (status) {
        case 400:
          apiError.message = 'Invalid request data'
          apiError.errors = data
          break
        case 401:
          apiError.message = 'Authentication required'
          break
        case 403:
          apiError.message = 'Permission denied'
          break
        case 404:
          apiError.message = 'Resource not found'
          break
        case 422:
          apiError.message = 'Validation error'
          apiError.errors = data
          break
        case 500:
          apiError.message = 'Server error'
          break
        default:
          apiError.message = data?.detail || data?.message || 'An error occurred'
      }
    } else if (error.request) {
      // Request made but no response received
      apiError.message = 'Network error - please check your connection'
      apiError.status = 0
    } else {
      // Something happened in setting up the request
      apiError.message = error.message || 'Request configuration error'
    }

    return Promise.reject(apiError)
  }
)

/**
 * API Service - Generic HTTP methods
 */
class ApiService {
  /**
   * GET request
   */
  async get<T = unknown>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await apiClient.get(url, config)
    return response.data
  }

  /**
   * POST request
   */
  async post<T = unknown, D = unknown>(
    url: string,
    data?: D,
    config?: AxiosRequestConfig
  ): Promise<T> {
    const response: AxiosResponse<T> = await apiClient.post(url, data, config)
    return response.data
  }

  /**
   * PUT request
   */
  async put<T = unknown, D = unknown>(
    url: string,
    data?: D,
    config?: AxiosRequestConfig
  ): Promise<T> {
    const response: AxiosResponse<T> = await apiClient.put(url, data, config)
    return response.data
  }

  /**
   * PATCH request
   */
  async patch<T = unknown, D = unknown>(
    url: string,
    data?: D,
    config?: AxiosRequestConfig
  ): Promise<T> {
    const response: AxiosResponse<T> = await apiClient.patch(url, data, config)
    return response.data
  }

  /**
   * DELETE request
   */
  async delete<T = unknown>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response: AxiosResponse<T> = await apiClient.delete(url, config)
    return response.data
  }

  /**
   * Get the raw axios instance for advanced usage
   */
  getInstance(): AxiosInstance {
    return apiClient
  }
}

// Export singleton instance
export const api = new ApiService()

// Export default for convenience
export default api
