<script setup lang="ts">
import { ref, onMounted } from 'vue'
import WaybillTable from './components/WaybillTable.vue'

const waybills = ref<any[]>([])

const getCookie = (name: string) => {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop()?.split(';').shift();
  return '';
}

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
      await loadWaybills();
    } else {
      const err = await response.json().catch(() => ({}));
      alert("Ошибка: " + (err.error || `Код ${response.status}`));
    }
  } catch (error) {
    console.error("Ошибка сети:", error);
  }
}

const reorderWaybills = async (ids: number[]) => {
  console.log("🚀 App.vue отправляет на сервер:", ids)
  try {
    const csrfToken = getCookie('csrftoken');
    const response = await fetch('http://127.0.0.1:8000/api/waybills/reorder/', {
      method: 'POST',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken || ''
      },
      body: JSON.stringify({ waybill_ids: ids })
    });

    if (response.ok) {
      // Если сервер сохранил, принудительно загружаем свежие данные из базы
      await loadWaybills(); 
    } else {
      console.error("Ошибка при сохранении порядка");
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
    <WaybillTable 
      v-model:waybills="waybills" 
      @update-status="updateStatus" 
      @reorder="reorderWaybills" 
    />
  </div>
</template>