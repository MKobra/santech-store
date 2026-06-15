import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api/client'

export const useCurrencyStore = defineStore('currency', () => {
  const currencies = ref([])
  const current = ref('rub')

  const currentRate = computed(() => currencies.value.find(c => c.code === current.value))
  const symbol = computed(() => currentRate.value?.label || '₽')
  const rate = computed(() => currentRate.value?.rate || 1)

  async function fetchCurrencies() {
    try {
      const res = await api.get('/currency')
      currencies.value = res.data
    } catch {}
  }

  function convert(price) {
    return (parseFloat(price) * rate.value).toFixed(2)
  }

  function setCurrency(code) {
    current.value = code
    localStorage.setItem('currency', code)
  }

  const saved = localStorage.getItem('currency')
  if (saved) current.value = saved

  return { currencies, current, currentRate, symbol, rate, fetchCurrencies, convert, setCurrency }
})
