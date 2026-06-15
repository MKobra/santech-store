<script setup>
import { ref, onMounted } from 'vue'
import api from '../api/client'
import ProductCard from '../components/ProductCard.vue'

const products = ref([])
const categories = ref([])

onMounted(async () => {
  try {
    const [prodRes, catRes] = await Promise.all([
      api.get('/products?limit=8'),
      api.get('/categories')
    ])
    products.value = prodRes.data.items || prodRes.data
    categories.value = catRes.data
  } catch {}
})
</script>

<template>
  <div>
    <section class="bg-gradient-to-br from-primary-600 to-primary-800 text-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 md:py-28">
        <div class="max-w-2xl">
          <h1 class="text-4xl md:text-5xl font-bold mb-6">Сантехника для ЖКХ</h1>
          <p class="text-lg md:text-xl text-primary-100 mb-8">Краны, раковины, смесители и комплектующие. Надёжность и качество по доступным ценам.</p>
          <router-link to="/catalog" class="inline-block bg-white text-primary-600 px-8 py-3 rounded-lg font-semibold hover:bg-primary-50 transition">Перейти в каталог</router-link>
        </div>
      </div>
    </section>

    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div class="flex items-center justify-between mb-8">
        <h2 class="text-2xl font-bold text-gray-900">Категории</h2>
        <router-link to="/catalog" class="text-sm text-primary-600 hover:text-primary-700 font-medium">Все категории →</router-link>
      </div>
      <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
        <router-link
          v-for="cat in categories"
          :key="cat.id"
          :to="`/catalog?category=${cat.slug}`"
          class="bg-white rounded-xl overflow-hidden shadow-sm hover:shadow-md transition group"
        >
          <div class="aspect-[3/2] bg-gray-100 overflow-hidden">
            <img
              v-if="cat.image"
              :src="cat.image"
              :alt="cat.name"
              class="w-full h-full object-cover group-hover:scale-105 transition duration-500"
            />
            <div v-else class="w-full h-full flex items-center justify-center text-gray-300">
              <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
              </svg>
            </div>
          </div>
          <div class="p-3 text-center">
            <h3 class="font-medium text-sm text-gray-900 group-hover:text-primary-600 transition">{{ cat.name }}</h3>
          </div>
        </router-link>
      </div>
    </section>

    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-16">
      <div class="flex items-center justify-between mb-8">
        <h2 class="text-2xl font-bold text-gray-900">Новинки</h2>
        <router-link to="/catalog" class="text-sm text-primary-600 hover:text-primary-700 font-medium">Смотреть все →</router-link>
      </div>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-6">
        <ProductCard v-for="product in products" :key="product.id" :product="product" />
      </div>
    </section>
  </div>
</template>
