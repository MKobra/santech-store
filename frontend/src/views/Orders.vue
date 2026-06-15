<script setup>
import { ref, onMounted } from 'vue'
import api from '../api/client'

const orders = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const res = await api.get('/orders')
    orders.value = res.data
  } catch {}
  loading.value = false
})

const statusMap = {
  pending: 'Ожидает',
  confirmed: 'Подтверждён',
  shipped: 'Отправлен',
  delivered: 'Доставлен',
  cancelled: 'Отменён',
}

const statusColor = {
  pending: 'text-yellow-600 bg-yellow-50',
  confirmed: 'text-blue-600 bg-blue-50',
  shipped: 'text-purple-600 bg-purple-50',
  delivered: 'text-green-600 bg-green-50',
  cancelled: 'text-red-600 bg-red-50',
}
</script>

<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold text-gray-900 mb-8">Мои заказы</h1>

    <div v-if="loading" class="text-center py-12 text-gray-400">Загрузка...</div>
    <div v-else-if="orders.length === 0" class="text-center py-16 text-gray-400">
      <p class="text-lg mb-4">У вас ещё нет заказов</p>
      <router-link to="/catalog" class="text-primary-600 font-medium">Начать покупки</router-link>
    </div>
    <div v-else class="space-y-6">
      <div v-for="order in orders" :key="order.id" class="bg-white rounded-xl shadow-sm p-6">
        <div class="flex items-center justify-between mb-4">
          <div>
            <span class="text-sm text-gray-500">Заказ #{{ order.id.slice(0, 8) }}</span>
            <span class="ml-4 text-sm text-gray-400">{{ new Date(order.created_at).toLocaleDateString('ru-RU') }}</span>
          </div>
          <span class="px-3 py-1 rounded-full text-sm font-medium" :class="statusColor[order.status] || 'bg-gray-100'">{{ statusMap[order.status] || order.status }}</span>
        </div>
        <div class="border-t pt-4 space-y-2">
          <div v-for="item in order.items" :key="item.id" class="flex justify-between text-sm">
            <span class="text-gray-600">Товар #{{ item.product_id.slice(0, 8) }} × {{ item.quantity }}</span>
            <span class="font-medium">{{ (item.price * item.quantity).toLocaleString('ru-RU') }} ₽</span>
          </div>
        </div>
        <div class="border-t pt-4 flex justify-between font-bold text-lg">
          <span>Итого</span>
          <span>{{ order.total_price.toLocaleString('ru-RU') }} ₽</span>
        </div>
      </div>
    </div>
  </div>
</template>
