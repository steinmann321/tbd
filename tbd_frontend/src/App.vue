<script setup lang="ts">
import { ref, onMounted } from 'vue'

const message = ref<string>('')
const loading = ref<boolean>(true)
const error = ref<string>('')

onMounted(async () => {
  try {
    const response = await fetch('http://localhost:8001/api/')
    const data = await response.json()
    message.value = data.message
  } catch (err) {
    error.value = 'Failed to fetch from Django backend'
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="container">
    <h1>Vue3 is up and running</h1>
    <div v-if="loading" class="status">Loading...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else class="message">Django says: "{{ message }}"</div>
  </div>
</template>

<style scoped>
.container {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  font-family: Arial, sans-serif;
  gap: 1rem;
}

h1 {
  font-size: 2.5rem;
  color: #42b883;
}

.message {
  font-size: 1.5rem;
  color: #35495e;
}

.status {
  color: #666;
}

.error {
  color: #ff4444;
}
</style>
