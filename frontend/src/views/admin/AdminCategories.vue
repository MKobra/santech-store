<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import api from '../../api/client'

const toast = useToast()
const categories = ref([])
const loading = ref(true)
const showForm = ref(false)
const editing = ref(null)

const form = ref({ name: '', slug: '', description: '', image: '' })

async function load() {
  try {
    const res = await api.get('/admin/categories')
    categories.value = res.data
  } catch {}
  loading.value = false
}

onMounted(load)

function openCreate() {
  editing.value = null
  form.value = { name: '', slug: '', description: '', image: '' }
  showForm.value = true
}

function openEdit(c) {
  editing.value = c.id
  form.value = { name: c.name, slug: c.slug, description: c.description || '', image: c.image || '' }
  showForm.value = true
}

async function save() {
  try {
    if (editing.value) {
      await api.put(`/admin/categories/${editing.value}`, form.value)
      toast.success('Категория обновлена')
    } else {
      await api.post('/admin/categories', form.value)
      toast.success('Категория создана')
    }
    showForm.value = false
    await load()
  } catch { toast.error('Ошибка') }
}

async function remove(id) {
  if (!confirm('Удалить категорию?')) return
  try {
    await api.delete(`/admin/categories/${id}`)
    toast.success('Удалено')
    await load()
  } catch { toast.error('Ошибка') }
}
</script>

<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-2xl font-bold text-gray-900">Категории</h1>
      <button @click="openCreate" class="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-primary-700 transition">+ Добавить</button>
    </div>

    <div v-if="showForm" class="bg-white rounded-xl p-6 shadow-sm mb-6">
      <h3 class="font-semibold text-gray-900 mb-4">{{ editing ? 'Редактировать' : 'Новая категория' }}</h3>
      <div class="grid grid-cols-2 gap-4">
        <div><label class="block text-xs text-gray-500 mb-1">Название</label><input v-model="form.name" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div><label class="block text-xs text-gray-500 mb-1">Slug</label><input v-model="form.slug" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
        <div class="col-span-2"><label class="block text-xs text-gray-500 mb-1">Описание</label><textarea v-model="form.description" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" rows="2"></textarea></div>
        <div class="col-span-2"><label class="block text-xs text-gray-500 mb-1">URL картинки</label><input v-model="form.image" class="w-full px-3 py-2 border rounded-lg text-sm outline-none focus:ring-2 focus:ring-primary-500" /></div>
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
          <tr><th class="px-4 py-3 font-medium text-gray-600">Название</th><th class="px-4 py-3 font-medium text-gray-600">Slug</th><th class="px-4 py-3 font-medium text-gray-600">Действия</th></tr>
        </thead>
        <tbody class="divide-y">
          <tr v-for="c in categories" :key="c.id" class="hover:bg-gray-50">
            <td class="px-4 py-3 flex items-center gap-2">
              <img v-if="c.image" :src="c.image" class="w-8 h-8 rounded object-cover" />
              {{ c.name }}
            </td>
            <td class="px-4 py-3 text-gray-500">{{ c.slug }}</td>
            <td class="px-4 py-3 flex gap-2">
              <button @click="openEdit(c)" class="text-primary-600 hover:text-primary-700 text-xs font-medium">Ред.</button>
              <button @click="remove(c.id)" class="text-red-500 hover:text-red-600 text-xs font-medium">Уд.</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
