<script setup>
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useCurrencyStore } from '../stores/currency'

const auth = useAuthStore()
const cart = useCartStore()
const currency = useCurrencyStore()
</script>

<template>
  <header class="bg-white shadow-sm sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        <router-link to="/" class="flex items-center gap-2">
          <span class="text-xl font-bold text-primary-600">SanTech</span>
          <span class="text-sm text-gray-400 hidden sm:inline">Store</span>
        </router-link>

        <nav class="hidden md:flex items-center gap-8">
          <router-link to="/" class="text-sm font-medium text-gray-600 hover:text-primary-600 transition">Главная</router-link>
          <router-link to="/catalog" class="text-sm font-medium text-gray-600 hover:text-primary-600 transition">Каталог</router-link>
        </nav>

        <div class="flex items-center gap-3">
          <div class="flex items-center bg-gray-100 rounded-lg p-0.5">
            <button
              v-for="c in currency.currencies"
              :key="c.code"
              @click="currency.setCurrency(c.code)"
              class="px-2.5 py-1 text-xs font-medium rounded-md transition"
              :class="currency.current === c.code ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-500 hover:text-gray-700'"
            >{{ c.label }}</button>
          </div>

          <router-link to="/cart" class="relative text-gray-600 hover:text-primary-600 transition">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
            </svg>
            <span v-if="cart.totalItems > 0" class="absolute -top-2 -right-2 bg-primary-600 text-white text-xs w-5 h-5 flex items-center justify-center rounded-full">{{ cart.totalItems }}</span>
          </router-link>

          <template v-if="auth.isAuthenticated">
            <router-link v-if="auth.user?.email === 'admin@santech.store'" to="/admin" class="text-sm text-primary-600 font-medium hover:text-primary-700 transition">Админка</router-link>
            <router-link to="/orders" class="text-sm text-gray-600 hover:text-primary-600 transition">Заказы</router-link>
            <button @click="auth.logout()" class="text-sm text-gray-500 hover:text-red-500 transition">Выйти</button>
          </template>
          <template v-else>
            <router-link to="/login" class="text-sm font-medium text-gray-600 hover:text-primary-600 transition">Войти</router-link>
            <router-link to="/register" class="text-sm font-medium bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 transition">Регистрация</router-link>
          </template>
        </div>
      </div>
    </div>
  </header>
</template>
