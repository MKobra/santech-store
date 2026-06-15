<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useCartStore } from '../stores/cart'
import { useCurrencyStore } from '../stores/currency'
import { useToast } from 'vue-toastification'
import api from '../api/client'

const route = useRoute()
const cart = useCartStore()
const currency = useCurrencyStore()
const toast = useToast()

const product = ref(null)
const loading = ref(true)
const currentImage = ref(0)

onMounted(async () => {
  try {
    const res = await api.get(`/products/${route.params.slug}`)
    product.value = res.data
  } catch {}
  loading.value = false
})

async function addToCart() {
  try {
    await cart.addItem(product.value.id)
    toast.success('Добавлено в корзину')
  } catch {
    toast.error('Ошибка')
  }
}
</script>

<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div v-if="loading" class="text-center py-12 text-gray-400">Загрузка...</div>
    <div v-else-if="!product" class="text-center py-12 text-gray-400">Товар не найден</div>
    <div v-else class="grid md:grid-cols-2 gap-8">
      <div>
        <div class="aspect-square bg-gray-100 rounded-xl overflow-hidden mb-4">
          <img
            v-if="product.images?.length"
            :src="product.images[currentImage]?.url"
            :alt="product.name"
            class="w-full h-full object-cover"
          />
          <div v-else class="w-full h-full flex items-center justify-center text-gray-300">
            <svg class="w-24 h-24" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
          </div>
        </div>
      </div>

      <div>
        <h1 class="text-3xl font-bold text-gray-900 mb-4">{{ product.name }}</h1>
        <div class="flex items-baseline gap-3 mb-6">
          <span class="text-3xl font-bold text-gray-900">{{ currency.symbol }}{{ currency.convert(product.price).replace('.', ',') }}</span>
          <span v-if="product.old_price" class="text-xl text-gray-400 line-through">{{ currency.symbol }}{{ currency.convert(product.old_price).replace('.', ',') }}</span>
        </div>

        <p v-if="product.description" class="text-gray-600 mb-8 leading-relaxed">{{ product.description }}</p>

        <div class="flex items-center gap-2 mb-6">
          <span class="text-sm text-gray-500">В наличии:</span>
          <span class="text-sm font-medium" :class="product.stock > 0 ? 'text-green-600' : 'text-red-600'">
            {{ product.stock > 0 ? `${product.stock} шт.` : 'Нет в наличии' }}
          </span>
        </div>

        <button
          @click="addToCart"
          :disabled="product.stock === 0"
          class="w-full bg-primary-600 text-white py-4 rounded-xl text-lg font-semibold hover:bg-primary-700 transition disabled:opacity-50 disabled:cursor-not-allowed"
        >{{ product.stock > 0 ? 'Добавить в корзину' : 'Нет в наличии' }}</button>
      </div>
    </div>
  </div>
</template>
