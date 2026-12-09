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
      credentials: 'include',
      cache: 'no-store'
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
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrfToken || '' },
      body: JSON.stringify({ status: newStatus })
    });
    if (response.ok) await loadWaybills();
  } catch (error) {
    console.error(error);
  }
}

// Умная очередь
let isSaving = false;
let pendingIds: number[] | null = null;

const reorderWaybills = async (ids: number[]) => {
  pendingIds = [...ids]; // Делаем копию
  if (isSaving) return;
  
  isSaving = true;
  while (pendingIds) {
    const idsToSave = pendingIds;
    pendingIds = null;

    try {
      const csrfToken = getCookie('csrftoken');
      await fetch('http://127.0.0.1:8000/api/waybills/reorder/', {
        method: 'POST',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrfToken || '' },
        body: JSON.stringify({ waybill_ids: idsToSave })
      });
      console.log("✅ Сохранено в базу:", idsToSave);
    } catch (error) {
      console.error("Ошибка сети:", error);
    }
  }
  isSaving = false;
}

onMounted(() => { loadWaybills(); })
</script>

<template>
  <div class="container mt-4">
    <h2>🚚 Доставки на сегодня (Vue)</h2>
    <!-- ВОЗВРАЩАЕМ v-model:waybills для идеальной синхронизации -->
    <WaybillTable 
      v-model:waybills="waybills" 
      @update-status="updateStatus" 
      @reorder="reorderWaybills" 
    />
  </div>
</template>