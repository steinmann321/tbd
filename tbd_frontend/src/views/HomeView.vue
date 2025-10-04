<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const handleLogout = async () => {
  try {
    await authStore.logout()
    router.push('/login')
  } catch (error) {
    router.push('/login')
  }
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center px-4">
    <div class="max-w-md w-full bg-white rounded-2xl shadow-xl p-8 text-center">
      <div class="mb-6 p-4 bg-yellow-50 border-2 border-yellow-400 rounded-lg">
        <p class="text-yellow-800 font-semibold text-sm">
          ⚠️ PLACEHOLDER - This is a temporary welcome page
        </p>
      </div>

      <h1 class="text-4xl font-bold text-gray-900 mb-4">Welcome!</h1>
      <p class="text-gray-600 mb-8">You are successfully logged in.</p>

      <button
        @click="handleLogout"
        data-test="logout-button"
        class="w-full bg-red-500 text-white font-semibold py-3 rounded-lg hover:bg-red-600 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2 transition-all"
      >
        Logout
      </button>
    </div>
  </div>
</template>
