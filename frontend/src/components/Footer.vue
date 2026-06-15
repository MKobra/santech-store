<script setup>
</script>

<template>
  <footer class="bg-gray-900 text-gray-400">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div>
          <h3 class="text-white font-semibold text-lg mb-4">SanTech Store</h3>
          <p class="text-sm">Магазин сантехники для ЖКХ. Краны, раковины, смесители и комплектующие.</p>
        </div>
        <div>
          <h3 class="text-white font-semibold text-lg mb-4">Категории</h3>
          <ul class="space-y-2 text-sm">
            <li><router-link to="/catalog" class="hover:text-white transition">Краны</router-link></li>
            <li><router-link to="/catalog" class="hover:text-white transition">Раковины</router-link></li>
            <li><router-link to="/catalog" class="hover:text-white transition">Смесители</router-link></li>
          </ul>
        </div>
        <div>
          <h3 class="text-white font-semibold text-lg mb-4">Контакты</h3>
          <ul class="space-y-2 text-sm">
            <li>info@santech.store</li>
            <li>+7 (800) 000-00-00</li>
          </ul>
        </div>
      </div>
      <div class="border-t border-gray-800 mt-8 pt-8 text-sm text-center">
        &copy; 2026 SanTech Store. Все права защищены.
      </div>
    </div>
  </footer>
</template>
