<script setup lang="ts">
import { onMounted } from 'vue'

onMounted(async () => {
  console.log("Vue запущен! Пробуем стучаться в Django...");
  try {
    const response = await fetch('http://127.0.0.1:8000/api/waybills/today/', {
      method: 'GET',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
      }
    });
    
    // Проверяем, успешен ли запрос (код 200)
    console.log("Статус ответа от Django:", response.status);
    
    const data = await response.json();
    console.log("🔥 Данные из Django прилетели:", data);
  } catch (error) {
    console.error("❌ Ошибка при запросе:", error);
  }
})
</script>

<template>
  <div class="container mt-4">
    <h1>Мое приложение на Vue</h1>
    <p>Загляни в консоль браузера (F12), чтобы увидеть данные из Django!</p>
  </div>
</template>