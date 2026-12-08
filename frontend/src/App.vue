<script setup lang="ts">
import { ref, onMounted } from 'vue'
import WaybillTable from './components/WaybillTable.vue'

// ref делает переменную "реактивной". Если она меняется — экран обновляется сам!
const waybills = ref<any[]>([])

onMounted(async () => {
  try {
    const response = await fetch('http://127.0.0.1:8000/api/waybills/today/', {
      credentials: 'include'
    });
    const data = await response.json();
    // Сохраняем данные в реактивную переменную
    waybills.value = data; 
    console.log("Данные загружены в таблицу!");
  } catch (error) {
    console.error("Ошибка:", error);
  }
})
</script>

<template>
  <div class="container mt-4">
    <h2>🚚 Доставки на сегодня (Vue)</h2>
    <!-- Передаем данные в наш компонент -->
    <WaybillTable :waybills="waybills" />
  </div>
</template>