<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import api from '../../api/client'

const router = useRouter()
const toast = useToast()
const products = ref([])
const loading = ref(true)
const showForm = ref(false)
const editing = ref(null)
const categories = ref([])

const form = ref({
  name: '', slug: '', description: '', price: '', old_price: '', category_id: '', stock: 0,
})

async function load() {
  try {
    const [prodRes, catRes] = await Promise.all([
      api.get('/admin/products'),
      api.get('/categories'),
    ])
    products.value = prodRes.data
    categories.value = catRes.data
  } catch {}
  loading.value = false
}

onMounted(load)

function openCreate() {
  editing.value = null
  form.value = { name: '', slug: '', description: '', price: '', old_price: '', category_id: categories.value[0]?.id || '', stock: 0 }
  showForm.value = true
}

function openEdit(p) {
  editing.value = p.id
  form.value = { name: p.name, slug: p.slug, description: p.description || '', price: p.price, old_price: p.old_price || '', category_id: p.category_id, stock: p.stock }
  showForm.value = true
}

async function save() {
  try {
    const payload = { ...form.value, price: parseFloat(form.value.price), old_price: form.value.old_price ? parseFloat(form.value.old_price) : null, stock: parseInt(form.value.stock) }
    if (editing.value) {
      await api.put(`/admin/products/${editing.value}`, payload)
      toast.success('Товар обновлён')
    } else {
      await api.post('/admin/products', payload)
      toast.success('Товар создан')
    }
    showForm.value = false
    await load()
  } catch {
    toast.error('Ошибка')
  }
}

async function remove(id) {
  if (!confirm('Удалить товар?')) return
  try {
    await api.delete(`/admin/products/${id}`)
    toast.success('Удалено')
    await load()
  } catch {
    toast.error('Ошибка')
  }
}
</script>

<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-2xl font-bold text-gray-900">Товары</h1>
      <button @click="openCreate" class="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-primary-700 transition">+ Добавить</button>
    </div>

    <div v-if="showForm" class="bg-white rounded-xl p-6 shadow-sm mb-6">
      <h3 class="font-semibold text-gray-900 mb-4">{{ editing ? 'Редактировать' : 'Новый товар' }}</h3>
      <div class="grid grid-cols-2 gap-4">
        <div><label class="block text-xs text-gray-500 mb-1">Название</label><input v-model="form.name" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div><label class="block text-xs text-gray-500 mb-1">Slug</label><input v-model="form.slug" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div class="col-span-2"><label class="block text-xs text-gray-500 mb-1">Описание</label><textarea v-model="form.description" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" rows="2"></textarea></div>
        <div><label class="block text-xs text-gray-500 mb-1">Цена (₽)</label><input v-model="form.price" type="number" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div><label class="block text-xs text-gray-500 mb-1">Старая цена</label><input v-model="form.old_price" type="number" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div><label class="block text-xs text-gray-500 mb-1">Категория</label>
          <select v-model="form.category_id" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500">
            <option v-for="c in categories" :key="c.id" :value="c.id">{{ c.name }}</option>
          </select>
        </div>
        <div><label class="block text-xs text-gray-500 mb-1">Остаток</label><input v-model="form.stock" type="number" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
      </div>
      <div class="flex gap-2 mt-4">
        <button @click="save" class="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-primary-700 transition">Сохранить</button>
        <button @click="showForm = false" class="px-4 py-2 rounded-lg text-sm border hover:bg-gray-50 transition">Отмена</button>
      </div>
    </div>

    <div v-if="loading" class="text-gray-400">Загрузка...</div>
    <div v-else class="bg-white rounded-xl shadow-sm overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left">
          <tr><th class="px-4 py-3 font-medium text-gray-600">Название</th><th class="px-4 py-3 font-medium text-gray-600">Цена</th><th class="px-4 py-3 font-medium text-gray-600">Остаток</th><th class="px-4 py-3 font-medium text-gray-600">Действия</th></tr>
        </thead>
        <tbody class="divide-y">
          <tr v-for="p in products" :key="p.id" class="hover:bg-gray-50">
            <td class="px-4 py-3">{{ p.name }}</td>
            <td class="px-4 py-3">{{ p.price }} ₽</td>
            <td class="px-4 py-3"><span :class="p.stock < 10 ? 'text-red-600 font-medium' : ''">{{ p.stock }}</span></td>
            <td class="px-4 py-3 flex gap-2">
              <button @click="openEdit(p)" class="text-primary-600 hover:text-primary-700 text-xs font-medium">Ред.</button>
              <button @click="remove(p.id)" class="text-red-500 hover:text-red-600 text-xs font-medium">Уд.</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
