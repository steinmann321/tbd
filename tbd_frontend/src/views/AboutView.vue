<template>
  <div class="min-h-[60vh] flex items-center justify-center px-4 py-12">
    <div class="max-w-3xl w-full bg-white rounded-2xl shadow-xl p-8 md:p-12">
      <h1 class="text-4xl md:text-5xl font-bold text-gray-900 mb-6 text-center">
        About This Project
      </h1>
      
      <div class="space-y-6 text-gray-700">
        <p class="text-lg leading-relaxed">
          This is a production-ready <strong class="text-emerald-600">Django + Vue 3 skeleton</strong> 
          designed to jumpstart your full-stack web applications.
        </p>

        <div class="bg-gradient-to-r from-purple-50 to-blue-50 rounded-xl p-6 border-l-4 border-purple-500">
          <h2 class="text-2xl font-semibold text-gray-900 mb-4">Tech Stack</h2>
          <ul class="space-y-2 text-gray-700">
            <li class="flex items-center">
              <span class="w-2 h-2 bg-purple-500 rounded-full mr-3"></span>
              <strong>Backend:</strong> Django 4.2.23 + Django REST Framework
            </li>
            <li class="flex items-center">
              <span class="w-2 h-2 bg-emerald-500 rounded-full mr-3"></span>
              <strong>Frontend:</strong> Vue 3 + TypeScript + Vite
            </li>
            <li class="flex items-center">
              <span class="w-2 h-2 bg-blue-500 rounded-full mr-3"></span>
              <strong>Styling:</strong> Tailwind CSS v4
            </li>
            <li class="flex items-center">
              <span class="w-2 h-2 bg-pink-500 rounded-full mr-3"></span>
              <strong>Testing:</strong> Pytest + Vitest with full coverage
            </li>
          </ul>
        </div>

        <div class="bg-gradient-to-r from-emerald-50 to-teal-50 rounded-xl p-6 border-l-4 border-emerald-500">
          <h2 class="text-2xl font-semibold text-gray-900 mb-4">Features</h2>
          <ul class="space-y-2 text-gray-700">
            <li class="flex items-start">
              <span class="text-emerald-600 font-bold mr-2">✓</span>
              Single-server deployment (Django serves Vue in production)
            </li>
            <li class="flex items-start">
              <span class="text-emerald-600 font-bold mr-2">✓</span>
              Hot-reload development mode with separate servers
            </li>
            <li class="flex items-start">
              <span class="text-emerald-600 font-bold mr-2">✓</span>
              SPA routing with Vue Router
            </li>
            <li class="flex items-start">
              <span class="text-emerald-600 font-bold mr-2">✓</span>
              Comprehensive test suite (26 tests, 100% integration coverage)
            </li>
            <li class="flex items-start">
              <span class="text-emerald-600 font-bold mr-2">✓</span>
              TDD-ready with pytest and Vitest
            </li>
          </ul>
        </div>

        <div class="text-center pt-6">
          <p class="text-sm text-gray-500 italic">
            Built with ❤️ as a reusable skeleton for future projects
          </p>
        </div>
      </div>
    </div>
  </div>
</template>
