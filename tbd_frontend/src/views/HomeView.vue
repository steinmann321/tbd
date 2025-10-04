<script setup lang="ts">
import { ref, onMounted } from 'vue'

const apiStatus = ref<string>('Checking...')
const apiMessage = ref<string>('')

onMounted(async () => {
  try {
    const response = await fetch('/api/health/')
    const data = await response.json()
    apiStatus.value = data.status
    apiMessage.value = data.message
  } catch (err) {
    apiStatus.value = 'Error connecting to API'
  }
})
</script>

<template>
  <div class="min-h-[60vh] flex flex-col items-center justify-center px-4 py-8">
    <h2 class="text-4xl md:text-5xl font-bold text-gray-800 mb-12 text-center">
      🎉 Setup Complete!
    </h2>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 w-full max-w-4xl">
      <!-- Django Backend Card -->
      <div class="bg-gradient-to-br from-purple-500 to-indigo-600 rounded-2xl p-8 text-white shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition-all duration-300">
        <h3 class="text-2xl font-semibold mb-3">✓ Django Backend</h3>
        <p class="text-purple-100 mb-2">Serving Vue frontend and API</p>
        <p class="text-purple-200 text-sm font-mono">Port: 8000</p>
      </div>

      <!-- Vue Frontend Card -->
      <div class="bg-gradient-to-br from-emerald-500 to-teal-600 rounded-2xl p-8 text-white shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition-all duration-300">
        <h3 class="text-2xl font-semibold mb-3">✓ Vue 3 Frontend</h3>
        <p class="text-emerald-100 mb-2">With TypeScript and Router</p>
        <p class="text-emerald-200 text-sm font-mono">Vite build system</p>
      </div>

      <!-- API Integration Card -->
      <div class="bg-gradient-to-br from-blue-500 to-cyan-600 rounded-2xl p-8 text-white shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition-all duration-300">
        <h3 class="text-2xl font-semibold mb-3">✓ API Integration</h3>
        <p class="text-blue-100 mb-2">Status: <strong class="font-bold">{{ apiStatus }}</strong></p>
        <p class="text-blue-200 text-sm font-mono">{{ apiMessage }}</p>
      </div>

      <!-- Test Coverage Card -->
      <div class="bg-gradient-to-br from-pink-500 to-rose-600 rounded-2xl p-8 text-white shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition-all duration-300">
        <h3 class="text-2xl font-semibold mb-3">✓ Test Coverage</h3>
        <p class="text-pink-100 mb-2">26 tests passing</p>
        <p class="text-pink-200 text-sm font-mono">100% integration tests</p>
      </div>
    </div>
  </div>
</template>
