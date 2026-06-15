<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api/client'

const stats = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const res = await api.get('/admin/stats')
    stats.value = res.data
  } catch {}
  loading.value = false
})
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-gray-900 mb-6">Дашборд</h1>
    <div v-if="loading" class="text-gray-400">Загрузка...</div>
    <div v-else class="grid grid-cols-2 md:grid-cols-4 gap-6">
      <div class="bg-white rounded-xl p-6 shadow-sm">
        <p class="text-3xl font-bold text-gray-900">{{ stats?.total_products }}</p>
        <p class="text-sm text-gray-500 mt-1">Товаров</p>
      </div>
      <div class="bg-white rounded-xl p-6 shadow-sm">
        <p class="text-3xl font-bold text-gray-900">{{ stats?.total_categories }}</p>
        <p class="text-sm text-gray-500 mt-1">Категорий</p>
      </div>
      <div class="bg-white rounded-xl p-6 shadow-sm">
        <p class="text-3xl font-bold text-gray-900">{{ stats?.total_orders }}</p>
        <p class="text-sm text-gray-500 mt-1">Заказов</p>
      </div>
      <div class="bg-white rounded-xl p-6 shadow-sm" :class="stats?.low_stock > 0 ? 'ring-2 ring-red-400' : ''">
        <p class="text-3xl font-bold" :class="stats?.low_stock > 0 ? 'text-red-600' : 'text-gray-900'">{{ stats?.low_stock }}</p>
        <p class="text-sm text-gray-500 mt-1">Мало на складе</p>
      </div>
    </div>
  </div>
</template>
