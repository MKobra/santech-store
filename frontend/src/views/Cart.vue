<script setup>
import { useCartStore } from '../stores/cart'
import { useAuthStore } from '../stores/auth'
import { useCurrencyStore } from '../stores/currency'
import { useToast } from 'vue-toastification'
import { useRouter } from 'vue-router'
import api from '../api/client'

const cart = useCartStore()
const auth = useAuthStore()
const currency = useCurrencyStore()
const toast = useToast()
const router = useRouter()

async function updateQty(item, delta) {
  const newQty = item.quantity + delta
  if (newQty < 1) return
  await cart.updateItem(item.id, newQty)
}

async function remove(itemId) {
  await cart.removeItem(itemId)
  toast.info('Товар удалён')
}

async function checkout() {
  if (!auth.isAuthenticated) {
    router.push('/login')
    return
  }
  try {
    await api.post('/orders')
    await cart.clearCart()
    toast.success('Заказ оформлен!')
    router.push('/orders')
  } catch {
    toast.error('Ошибка при оформлении')
  }
}
</script>

<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold text-gray-900 mb-8">Корзина</h1>

    <div v-if="cart.items.length === 0" class="text-center py-16">
      <svg class="w-20 h-20 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
      </svg>
      <p class="text-gray-400 text-lg mb-4">Корзина пуста</p>
      <router-link to="/catalog" class="text-primary-600 font-medium hover:text-primary-700">Перейти в каталог</router-link>
    </div>

    <div v-else class="grid lg:grid-cols-3 gap-8">
      <div class="lg:col-span-2 space-y-4">
        <div v-for="item in cart.items" :key="item.id" class="bg-white rounded-xl p-4 flex items-center gap-4 shadow-sm">
          <div class="w-20 h-20 bg-gray-100 rounded-lg overflow-hidden flex-shrink-0">
            <img
              v-if="item.product?.images?.length"
              :src="item.product.images[0]?.url"
              class="w-full h-full object-cover"
            />
          </div>
          <div class="flex-1 min-w-0">
            <router-link :to="`/product/${item.product?.slug}`" class="font-medium text-gray-900 hover:text-primary-600 transition truncate block">{{ item.product?.name }}</router-link>
            <p class="text-sm text-gray-500 mt-1">{{ currency.symbol }}{{ currency.convert(item.product?.price || 0).replace('.', ',') }}</p>
          </div>
          <div class="flex items-center gap-2">
            <button @click="updateQty(item, -1)" class="w-8 h-8 rounded-full bg-gray-100 flex items-center justify-center hover:bg-gray-200 transition">−</button>
            <span class="w-8 text-center font-medium">{{ item.quantity }}</span>
            <button @click="updateQty(item, 1)" class="w-8 h-8 rounded-full bg-gray-100 flex items-center justify-center hover:bg-gray-200 transition">+</button>
          </div>
          <div class="text-right">
            <p class="font-semibold">{{ currency.symbol }}{{ (currency.convert((item.product?.price || 0) * item.quantity)).replace('.', ',') }}</p>
            <button @click="remove(item.id)" class="text-sm text-red-500 hover:text-red-600 mt-1">Удалить</button>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-xl p-6 shadow-sm h-fit sticky top-24">
        <h3 class="text-lg font-semibold text-gray-900 mb-4">Итого</h3>
        <div class="flex justify-between mb-2 text-sm text-gray-600">
          <span>Товары ({{ cart.totalItems }})</span>
          <span>{{ currency.symbol }}{{ currency.convert(cart.totalPrice).replace('.', ',') }}</span>
        </div>
        <div class="border-t pt-4 mt-4 flex justify-between font-bold text-lg">
          <span>Итого</span>
          <span>{{ currency.symbol }}{{ currency.convert(cart.totalPrice).replace('.', ',') }}</span>
        </div>
        <button @click="checkout" class="w-full mt-6 bg-primary-600 text-white py-3 rounded-xl font-semibold hover:bg-primary-700 transition">Оформить заказ</button>
      </div>
    </div>
  </div>
</template>
