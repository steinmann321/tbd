<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <div class="min-h-screen bg-gray-50">
    <header class="bg-white shadow-sm border-b-4 border-emerald-500">
      <div class="max-w-7xl mx-auto px-4 py-6">
        <h1 class="text-3xl md:text-4xl font-bold text-gray-900 text-center mb-2">
          Basic Django/Vue3 setup done
        </h1>
        <p class="text-center text-emerald-600 font-medium text-sm md:text-base">
          ✓ Django serving Vue frontend | ✓ SPA routing | ✓ API integration ready
        </p>
      </div>
    </header>

    <nav class="bg-white shadow-sm">
      <div class="max-w-7xl mx-auto px-4">
        <div class="flex justify-center space-x-8 py-4">
          <RouterLink
            to="/"
            class="px-6 py-2 rounded-lg font-semibold text-gray-700 hover:bg-emerald-500 hover:text-white transition-colors duration-200"
            active-class="bg-gray-900 text-white hover:bg-gray-800"
          >
            Home
          </RouterLink>
          <RouterLink
            to="/about"
            class="px-6 py-2 rounded-lg font-semibold text-gray-700 hover:bg-emerald-500 hover:text-white transition-colors duration-200"
            active-class="bg-gray-900 text-white hover:bg-gray-800"
          >
            About
          </RouterLink>
          <RouterLink
            to="/login"
            class="px-6 py-2 rounded-lg font-semibold text-gray-700 hover:bg-emerald-500 hover:text-white transition-colors duration-200"
            active-class="bg-gray-900 text-white hover:bg-gray-800"
          >
            Login
          </RouterLink>
          <RouterLink
            to="/register"
            class="px-6 py-2 rounded-lg font-semibold text-gray-700 hover:bg-emerald-500 hover:text-white transition-colors duration-200"
            active-class="bg-gray-900 text-white hover:bg-gray-800"
          >
            Register
          </RouterLink>
        </div>
      </div>
    </nav>

    <main class="max-w-7xl mx-auto">
      <RouterView />
    </main>
  </div>
</template>
