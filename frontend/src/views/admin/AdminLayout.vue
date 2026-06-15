<script setup>
import { computed } from 'vue'
import { useAuthStore } from '../../stores/auth'

const auth = useAuthStore()
const isAdmin = computed(() => auth.user?.email === 'admin@santech.store')
</script>

<template>
  <div v-if="!auth.isAuthenticated || !isAdmin" class="text-center py-16">
    <p class="text-gray-400 text-lg">Доступ только для администратора</p>
    <router-link to="/" class="text-primary-600 font-medium mt-2 inline-block">На главную</router-link>
  </div>
  <div v-else class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="flex gap-8">
      <aside class="w-56 flex-shrink-0">
        <nav class="space-y-1 sticky top-24">
          <router-link to="/admin" class="flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium transition" :class="$route.path === '/admin' ? 'bg-primary-50 text-primary-700' : 'text-gray-600 hover:bg-gray-50'">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zm10 0a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zm10 0a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z"/></svg>
            Дашборд
          </router-link>
          <router-link to="/admin/products" class="flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium transition" :class="$route.path.startsWith('/admin/products') ? 'bg-primary-50 text-primary-700' : 'text-gray-600 hover:bg-gray-50'">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/></svg>
            Товары
          </router-link>
          <router-link to="/admin/categories" class="flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium transition" :class="$route.path.startsWith('/admin/categories') ? 'bg-primary-50 text-primary-700' : 'text-gray-600 hover:bg-gray-50'">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"/></svg>
            Категории
          </router-link>
        </nav>
      </aside>
      <main class="flex-1 min-w-0">
        <router-view />
      </main>
    </div>
  </div>
</template>
