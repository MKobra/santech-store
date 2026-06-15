<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from './stores/auth'
import { useCartStore } from './stores/cart'
import { useCurrencyStore } from './stores/currency'
import Navbar from './components/Navbar.vue'
import Footer from './components/Footer.vue'

const auth = useAuthStore()
const cart = useCartStore()
const currency = useCurrencyStore()

onMounted(async () => {
  await currency.fetchCurrencies()
  if (auth.token) {
    await auth.fetchMe()
    await cart.fetchCart()
  }
})
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <Navbar />
    <main class="flex-1">
      <router-view />
    </main>
    <Footer />
  </div>
</template>
