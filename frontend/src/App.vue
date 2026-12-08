<script setup lang="ts">
import { ref, onMounted } from 'vue'
import WaybillTable from './components/WaybillTable.vue'

const waybills = ref<any[]>([])

// Функция загрузки данных (вынесена отдельно, чтобы вызывать повторно)
const loadWaybills = async () => {
  try {
    const response = await fetch('http://127.0.0.1:8000/api/waybills/today/', {
      credentials: 'include'
    });
    waybills.value = await response.json();
  } catch (error) {
    console.error("Ошибка при загрузке:", error);
  }
}

// Надежная функция получения куки
const getCookie = (name: string) => {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop()?.split(';').shift();
  return '';
}

const updateStatus = async (id: number, newStatus: string) => {
  try {
    const csrfToken = getCookie('csrftoken');

    const response = await fetch(`http://127.0.0.1:8000/api/waybills/${id}/status/`, {
      method: 'PATCH',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken || ''
      },
      body: JSON.stringify({ status: newStatus })
    });

    if (response.ok) {
      console.log("Статус успешно изменен!");
      await loadWaybills(); // Обновляем таблицу
    } else {
      // Если ошибка, пытаемся прочитать JSON, если не получается — выводим статус
      const err = await response.json().catch(() => ({}));
      alert("Ошибка: " + (err.error || `Код ${response.status}`));
    }
  } catch (error) {
    console.error("Ошибка сети:", error);
  }
}

onMounted(() => {
  loadWaybills();
})
</script>

<template>
  <div class="container mt-4">
    <h2>🚚 Доставки на сегодня (Vue)</h2>
    <!-- Слушаем событие update-status из компонента -->
    <WaybillTable 
      :waybills="waybills" 
      @update-status="updateStatus" 
    />
  </div>
</template>