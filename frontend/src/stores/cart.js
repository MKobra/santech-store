import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api/client'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])

  const totalItems = computed(() => items.value.reduce((sum, i) => sum + i.quantity, 0))
  const totalPrice = computed(() => items.value.reduce((sum, i) => sum + (i.product?.price || 0) * i.quantity, 0))

  async function fetchCart() {
    try {
      const res = await api.get('/cart')
      items.value = res.data.items || []
    } catch {
      items.value = []
    }
  }

  async function addItem(productId, quantity = 1) {
    const res = await api.post('/cart/items', { product_id: productId, quantity })
    items.value = res.data.items || []
  }

  async function updateItem(itemId, quantity) {
    const res = await api.put(`/cart/items/${itemId}`, { quantity })
    items.value = res.data.items || []
  }

  async function removeItem(itemId) {
    const res = await api.delete(`/cart/items/${itemId}`)
    items.value = res.data.items || []
  }

  async function clearCart() {
    await api.delete('/cart')
    items.value = []
  }

  return { items, totalItems, totalPrice, fetchCart, addItem, updateItem, removeItem, clearCart }
})
