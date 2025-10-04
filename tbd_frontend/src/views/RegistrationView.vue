<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

// Form state
const email = ref('')
const password = ref('')
const passwordConfirm = ref('')
const firstName = ref('')
const lastName = ref('')
const showPassword = ref(false)
const showPasswordConfirm = ref(false)
const errors = ref<Record<string, string>>({})
const emailInput = ref<HTMLInputElement | null>(null)

// Loading state
const isSubmitting = ref(false)

// Check if already authenticated and redirect
onMounted(() => {
  if (authStore.isAuthenticated) {
    router.push('/')
  }

  // Auto-focus email field
  emailInput.value?.focus()
})

// Computed property for submit button state
const canSubmit = computed(
  () => !isSubmitting.value && email.value && password.value && passwordConfirm.value,
)

/**
 * Validate email format
 */
const isValidEmail = (email: string): boolean => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return emailRegex.test(email)
}

/**
 * Validate form and return true if valid
 */
const validateForm = (): boolean => {
  errors.value = {}

  // Email validation
  if (!email.value) {
    errors.value.email = 'Email is required'
  } else if (!isValidEmail(email.value)) {
    errors.value.email = 'Please enter a valid email address'
  }

  // Password validation
  if (!password.value) {
    errors.value.password = 'Password is required'
  } else if (password.value.length < 8) {
    errors.value.password = 'Password must be at least 8 characters'
  }

  // Password confirmation validation
  if (!passwordConfirm.value) {
    errors.value.password_confirm = 'Please confirm your password'
  } else if (password.value !== passwordConfirm.value) {
    errors.value.password_confirm = 'Passwords do not match'
  }

  return Object.keys(errors.value).length === 0
}

/**
 * Handle form submission
 */
const handleSubmit = async () => {
  // Prevent double submission
  if (isSubmitting.value) {
    return
  }

  // Validate form
  if (!validateForm()) {
    return
  }

  isSubmitting.value = true
  errors.value = {}

  try {
    await authStore.register({
      email: email.value,
      password: password.value,
      password_confirm: passwordConfirm.value,
      first_name: firstName.value || undefined,
      last_name: lastName.value || undefined,
    })

    // Redirect to intended page or home
    const redirectPath = (route.query.redirect as string) || '/'
    router.push(redirectPath)
  } catch (error) {
    // Error is already set in authStore.error
    errors.value.form = authStore.error || 'Registration failed. Please try again.'

    // Clear passwords for security
    password.value = ''
    passwordConfirm.value = ''
  } finally {
    isSubmitting.value = false
  }
}

/**
 * Toggle password visibility
 */
const togglePasswordVisibility = () => {
  showPassword.value = !showPassword.value
}

/**
 * Toggle password confirmation visibility
 */
const togglePasswordConfirmVisibility = () => {
  showPasswordConfirm.value = !showPasswordConfirm.value
}
</script>

<template>
  <div class="min-h-[60vh] flex items-center justify-center px-4 py-12">
    <div class="max-w-md w-full bg-white rounded-2xl shadow-xl p-8">
      <h1 class="text-3xl md:text-4xl font-bold text-gray-900 mb-6 text-center">
        Create Your Account
      </h1>

      <!-- Form Error Display -->
      <div
        v-if="errors.form"
        class="mb-4 p-4 bg-red-50 border-l-4 border-red-500 rounded-r"
        data-test="form-error"
      >
        <p class="text-red-700 text-sm">{{ errors.form }}</p>
      </div>

      <form @submit.prevent="handleSubmit" data-test="registration-form" novalidate>
        <!-- Email Field -->
        <div class="mb-4">
          <label for="email" class="block text-gray-700 font-medium mb-2">
            Email Address <span class="text-red-500">*</span>
          </label>
          <input
            id="email"
            ref="emailInput"
            v-model="email"
            type="email"
            placeholder="your@email.com"
            data-test="email-input"
            aria-label="Email Address"
            class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all"
            :class="{ 'border-red-500 focus:ring-red-500': errors.email }"
            :disabled="isSubmitting"
            @input="errors.email = ''"
          />
          <p v-if="errors.email" class="mt-1 text-red-600 text-sm" data-test="email-error">
            {{ errors.email }}
          </p>
        </div>

        <!-- First Name Field -->
        <div class="mb-4">
          <label for="firstName" class="block text-gray-700 font-medium mb-2">
            First Name
          </label>
          <input
            id="firstName"
            v-model="firstName"
            type="text"
            placeholder="John"
            data-test="first-name-input"
            aria-label="First Name"
            class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all"
            :disabled="isSubmitting"
          />
        </div>

        <!-- Last Name Field -->
        <div class="mb-4">
          <label for="lastName" class="block text-gray-700 font-medium mb-2"> Last Name </label>
          <input
            id="lastName"
            v-model="lastName"
            type="text"
            placeholder="Doe"
            data-test="last-name-input"
            aria-label="Last Name"
            class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all"
            :disabled="isSubmitting"
          />
        </div>

        <!-- Password Field -->
        <div class="mb-4">
          <label for="password" class="block text-gray-700 font-medium mb-2">
            Password <span class="text-red-500">*</span>
          </label>
          <div class="relative">
            <input
              id="password"
              v-model="password"
              :type="showPassword ? 'text' : 'password'"
              placeholder="At least 8 characters"
              data-test="password-input"
              aria-label="Password"
              class="w-full px-4 py-3 pr-12 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all"
              :class="{ 'border-red-500 focus:ring-red-500': errors.password }"
              :disabled="isSubmitting"
              @input="errors.password = ''"
            />
            <button
              type="button"
              @click="togglePasswordVisibility"
              data-test="password-toggle"
              class="absolute right-3 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-700 focus:outline-none"
              :disabled="isSubmitting"
            >
              <svg
                v-if="!showPassword"
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M2.036 12.322a1.012 1.012 0 010-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178z"
                />
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"
                />
              </svg>
              <svg
                v-else
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M3.98 8.223A10.477 10.477 0 001.934 12C3.226 16.338 7.244 19.5 12 19.5c.993 0 1.953-.138 2.863-.395M6.228 6.228A10.45 10.45 0 0112 4.5c4.756 0 8.773 3.162 10.065 7.498a10.523 10.523 0 01-4.293 5.774M6.228 6.228L3 3m3.228 3.228l3.65 3.65m7.894 7.894L21 21m-3.228-3.228l-3.65-3.65m0 0a3 3 0 10-4.243-4.243m4.242 4.242L9.88 9.88"
                />
              </svg>
            </button>
          </div>
          <p v-if="errors.password" class="mt-1 text-red-600 text-sm" data-test="password-error">
            {{ errors.password }}
          </p>
        </div>

        <!-- Password Confirmation Field -->
        <div class="mb-6">
          <label for="passwordConfirm" class="block text-gray-700 font-medium mb-2">
            Confirm Password <span class="text-red-500">*</span>
          </label>
          <div class="relative">
            <input
              id="passwordConfirm"
              v-model="passwordConfirm"
              :type="showPasswordConfirm ? 'text' : 'password'"
              placeholder="Re-enter your password"
              data-test="password-confirm-input"
              aria-label="Confirm Password"
              class="w-full px-4 py-3 pr-12 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all"
              :class="{ 'border-red-500 focus:ring-red-500': errors.password_confirm }"
              :disabled="isSubmitting"
              @input="errors.password_confirm = ''"
            />
            <button
              type="button"
              @click="togglePasswordConfirmVisibility"
              data-test="password-confirm-toggle"
              class="absolute right-3 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-700 focus:outline-none"
              :disabled="isSubmitting"
            >
              <svg
                v-if="!showPasswordConfirm"
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M2.036 12.322a1.012 1.012 0 010-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178z"
                />
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"
                />
              </svg>
              <svg
                v-else
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M3.98 8.223A10.477 10.477 0 001.934 12C3.226 16.338 7.244 19.5 12 19.5c.993 0 1.953-.138 2.863-.395M6.228 6.228A10.45 10.45 0 0112 4.5c4.756 0 8.773 3.162 10.065 7.498a10.523 10.523 0 01-4.293 5.774M6.228 6.228L3 3m3.228 3.228l3.65 3.65m7.894 7.894L21 21m-3.228-3.228l-3.65-3.65m0 0a3 3 0 10-4.243-4.243m4.242 4.242L9.88 9.88"
                />
              </svg>
            </button>
          </div>
          <p
            v-if="errors.password_confirm"
            class="mt-1 text-red-600 text-sm"
            data-test="password-confirm-error"
          >
            {{ errors.password_confirm }}
          </p>
        </div>

        <!-- Submit Button -->
        <button
          type="submit"
          data-test="submit-button"
          class="w-full bg-emerald-500 text-white font-semibold py-3 rounded-lg hover:bg-emerald-600 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:ring-offset-2 transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
          :disabled="!canSubmit"
        >
          <svg
            v-if="isSubmitting"
            class="animate-spin -ml-1 mr-3 h-5 w-5 text-white"
            xmlns="http://www.w3.org/2000/svg"
            fill="none"
            viewBox="0 0 24 24"
            data-test="loading-spinner"
          >
            <circle
              class="opacity-25"
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              stroke-width="4"
            ></circle>
            <path
              class="opacity-75"
              fill="currentColor"
              d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
            ></path>
          </svg>
          {{ isSubmitting ? 'Creating Account...' : 'Register' }}
        </button>
      </form>

      <!-- Login Link -->
      <div class="mt-6 text-center">
        <p class="text-gray-600 text-sm">
          Already have an account?
          <router-link
            to="/login"
            data-test="login-link"
            class="text-emerald-600 hover:text-emerald-700 font-medium hover:underline"
          >
            Login
          </router-link>
        </p>
      </div>
    </div>
  </div>
</template>
