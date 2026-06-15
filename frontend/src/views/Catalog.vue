<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../api/client'
import ProductCard from '../components/ProductCard.vue'

const route = useRoute()
const router = useRouter()
const products = ref([])
const categories = ref([])
const loading = ref(true)
const total = ref(0)
const page = ref(parseInt(route.query.page) || 1)
const limit = 12
const searchQuery = ref(route.query.search || '')
const minPrice = ref(route.query.min_price || '')
const maxPrice = ref(route.query.max_price || '')

const totalPages = ref(1)

async function fetchProducts() {
  loading.value = true
  try {
    const params = { page: page.value, limit }
    if (route.query.category) params.category = route.query.category
    if (route.query.search) params.search = route.query.search
    if (route.query.min_price) params.min_price = route.query.min_price
    if (route.query.max_price) params.max_price = route.query.max_price
    const res = await api.get('/products', { params })
    products.value = res.data.items
    total.value = res.data.total
    totalPages.value = Math.ceil(res.data.total / limit)
  } catch {}
  loading.value = false
}

function updateQuery() {
  const q = {}
  if (route.query.category) q.category = route.query.category
  if (searchQuery.value) q.search = searchQuery.value
  if (minPrice.value) q.min_price = minPrice.value
  if (maxPrice.value) q.max_price = maxPrice.value
  if (page.value > 1) q.page = page.value
  router.replace({ query: q })
}

function goToPage(p) {
  page.value = p
  updateQuery()
}

function applyFilters() {
  page.value = 1
  updateQuery()
}

function clearFilters() {
  searchQuery.value = ''
  minPrice.value = ''
  maxPrice.value = ''
  page.value = 1
  router.replace({ query: { category: route.query.category || undefined } })
}

onMounted(async () => {
  const res = await api.get('/categories')
  categories.value = res.data
  await fetchProducts()
})

watch(() => route.query, () => {
  page.value = parseInt(route.query.page) || 1
  searchQuery.value = route.query.search || ''
  minPrice.value = route.query.min_price || ''
  maxPrice.value = route.query.max_price || ''
  fetchProducts()
})
</script>

<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold text-gray-900 mb-8">Каталог товаров</h1>

    <div class="flex flex-wrap gap-2 mb-6">
      <router-link
        to="/catalog"
        class="px-4 py-2 rounded-lg text-sm font-medium transition"
        :class="!route.query.category ? 'bg-primary-600 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'"
      >Все</router-link>
      <router-link
        v-for="cat in categories"
        :key="cat.id"
        :to="`/catalog?category=${cat.slug}`"
        class="px-4 py-2 rounded-lg text-sm font-medium transition"
        :class="route.query.category === cat.slug ? 'bg-primary-600 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'"
      >{{ cat.name }}</router-link>
    </div>

    <div class="bg-white rounded-xl p-4 mb-6 flex flex-wrap gap-3 items-end shadow-sm">
      <div>
        <label class="block text-xs text-gray-500 mb-1">Поиск</label>
        <input v-model="searchQuery" @keyup.enter="applyFilters" placeholder="Название..." class="px-3 py-2 border rounded-lg text-sm w-48 outline-none focus:ring-2 focus:ring-primary-500" />
      </div>
      <div>
        <label class="block text-xs text-gray-500 mb-1">Цена от</label>
        <input v-model="minPrice" type="number" placeholder="0" class="px-3 py-2 border rounded-lg text-sm w-24 outline-none focus:ring-2 focus:ring-primary-500" />
      </div>
      <div>
        <label class="block text-xs text-gray-500 mb-1">до</label>
        <input v-model="maxPrice" type="number" placeholder="99999" class="px-3 py-2 border rounded-lg text-sm w-24 outline-none focus:ring-2 focus:ring-primary-500" />
      </div>
      <button @click="applyFilters" class="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-primary-700 transition">Применить</button>
      <button @click="clearFilters" class="text-gray-500 px-3 py-2 text-sm hover:text-gray-700 transition">Сбросить</button>
    </div>

    <div v-if="loading" class="text-center py-12 text-gray-400">Загрузка...</div>
    <div v-else-if="products.length === 0" class="text-center py-12 text-gray-400">
      <p class="text-lg mb-2">Товары не найдены</p>
      <button @click="clearFilters" class="text-primary-600 font-medium text-sm">Сбросить фильтры</button>
    </div>
    <div v-else>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-6">
        <ProductCard v-for="product in products" :key="product.id" :product="product" />
      </div>

      <div v-if="totalPages > 1" class="flex items-center justify-center gap-2 mt-10">
        <button @click="goToPage(page - 1)" :disabled="page <= 1" class="px-3 py-2 rounded-lg text-sm border hover:bg-gray-50 transition disabled:opacity-30 disabled:cursor-not-allowed">←</button>
        <button
          v-for="p in totalPages"
          :key="p"
          @click="goToPage(p)"
          class="w-9 h-9 rounded-lg text-sm font-medium transition"
          :class="p === page ? 'bg-primary-600 text-white' : 'border hover:bg-gray-50'"
        >{{ p }}</button>
        <button @click="goToPage(page + 1)" :disabled="page >= totalPages" class="px-3 py-2 rounded-lg text-sm border hover:bg-gray-50 transition disabled:opacity-30 disabled:cursor-not-allowed">→</button>
      </div>
    </div>
  </div>
</template>
