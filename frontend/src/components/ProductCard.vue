<script setup>
import { useCartStore } from '../stores/cart'
import { useCurrencyStore } from '../stores/currency'
import { useToast } from 'vue-toastification'

const props = defineProps({
  product: { type: Object, required: true }
})

const cart = useCartStore()
const currency = useCurrencyStore()
const toast = useToast()

async function addToCart() {
  try {
    await cart.addItem(props.product.id)
    toast.success('Товар добавлен в корзину')
  } catch {
    toast.error('Ошибка при добавлении')
  }
}
</script>

<template>
  <div class="bg-white rounded-xl shadow-sm hover:shadow-md transition overflow-hidden group">
    <router-link :to="`/product/${product.slug}`" class="block">
      <div class="aspect-square bg-gray-100 overflow-hidden">
        <img
          v-if="product.images?.length"
          :src="product.images.find(i => i.is_primary)?.url || product.images[0]?.url"
          :alt="product.name"
          class="w-full h-full object-cover group-hover:scale-105 transition duration-500"
        />
        <div v-else class="w-full h-full flex items-center justify-center text-gray-300">
          <svg class="w-16 h-16" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
        </div>
      </div>
    </router-link>
    <div class="p-4">
      <router-link :to="`/product/${product.slug}`">
        <h3 class="font-medium text-gray-900 text-sm mb-2 line-clamp-2 hover:text-primary-600 transition">{{ product.name }}</h3>
      </router-link>
      <div class="flex items-center justify-between">
        <div>
          <span class="text-lg font-bold text-gray-900">{{ currency.symbol }}{{ currency.convert(product.price).replace('.', ',') }}</span>
          <span v-if="product.old_price" class="ml-2 text-sm text-gray-400 line-through">{{ currency.symbol }}{{ currency.convert(product.old_price).replace('.', ',') }}</span>
        </div>
      </div>
      <button @click="addToCart" class="mt-3 w-full bg-primary-600 text-white py-2 rounded-lg text-sm font-medium hover:bg-primary-700 transition">В корзину</button>
    </div>
  </div>
</template>
