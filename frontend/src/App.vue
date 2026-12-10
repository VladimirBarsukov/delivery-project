<script setup lang="ts">
import { ref, onMounted } from 'vue'
import WaybillTable from './components/WaybillTable.vue'
import LoginForm from './components/LoginForm.vue'

const waybills = ref<any[]>([])
const isAuthenticated = ref(false)

const getToken = () => localStorage.getItem('access_token');

const loadWaybills = async () => {
  const token = getToken();
  if (!token) return;

  try {
    const response = await fetch('/api/waybills/today/', {
      headers: { 'Authorization': `Bearer ${token}` },
      cache: 'no-store'
    });
    
    if (response.status === 401) {
      logout();
      return;
    }
    waybills.value = await response.json();
  } catch (error) {
    console.error("Ошибка при загрузке:", error);
  }
}

const updateStatus = async (id: number, newStatus: string) => {
  const token = getToken();
  try {
    const response = await fetch(`/api/waybills/${id}/status/`, {
      method: 'PATCH',
      headers: { 
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}` 
      },
      body: JSON.stringify({ status: newStatus })
    });
    if (response.ok) await loadWaybills();
  } catch (error) {
    console.error(error);
  }
}

const syncWith1C = async () => {
  const token = getToken();
  if (!token) return;

  try {
    const response = await fetch('/api/waybills/sync/', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` }
    });
    
    if (response.ok) {
      const data = await response.json();
      alert(`Синхронизация успешна! Добавлено: ${data.created}, обновлено: ${data.updated}`);
      await loadWaybills();
    } else {
      alert("Ошибка при синхронизации");
    }
  } catch (error) {
    console.error("Ошибка сети:", error);
  }
}

// Умная очередь для Drag-and-Drop
let isSaving = false;
let pendingIds: number[] | null = null;

const reorderWaybills = async (ids: number[]) => {
  const token = getToken();
  pendingIds = [...ids];
  if (isSaving) return;
  
  isSaving = true;
  while (pendingIds) {
    const idsToSave = pendingIds;
    pendingIds = null;
    try {
      await fetch('/api/waybills/reorder/', {
        method: 'POST',
        headers: { 
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ waybill_ids: idsToSave })
      });
    } catch (error) {
      console.error("Ошибка сети:", error);
    }
  }
  isSaving = false;
}

// WebSockets
let ws: WebSocket | null = null;

const connectWebSocket = () => {
  const wsProtocol = window.location.protocol === "https:" ? "wss://" : "ws://";
  ws = new WebSocket(`${wsProtocol}${window.location.host}/ws/waybills/`);

  ws.onopen = () => console.log("✅ WebSocket подключен!");

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.type === "waybill_updated" || data.type === "waybills_reordered") {
      loadWaybills();
    }
  };

  ws.onclose = () => setTimeout(connectWebSocket, 3000);
};

const handleLoginSuccess = () => {
  isAuthenticated.value = true;
  loadWaybills();
  connectWebSocket(); 
};

const logout = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  isAuthenticated.value = false;
  waybills.value = [];
  if (ws) {
    ws.onclose = null; // Отключаем переподключение
    ws.close();
  }
}

onMounted(() => {
  const token = getToken();
  if (token) {
    isAuthenticated.value = true;
    loadWaybills();
    connectWebSocket();
  }
})
</script>

<template>
  <div class="container mt-4">
    <div v-if="!isAuthenticated">
      <LoginForm @login-success="handleLoginSuccess" />
    </div>

    <div v-else>
      <!-- Используем flex-column для телефона и flex-md-row для компа -->
      <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-3 gap-2">
        <h2 class="mb-0">🚚 Доставки на сегодня</h2>
        
        <div class="d-flex align-items-center gap-2">
          <span class="text-muted fw-bold">Осталось: {{ waybills.length }}</span>
          
          <button @click="syncWith1C" class="btn btn-outline-success btn-sm">
            Синхронизировать
          </button>
          
          <button @click="logout" class="btn btn-outline-secondary btn-sm">Выйти</button>
        </div>
      </div>
      
      <WaybillTable 
        v-model:waybills="waybills" 
        @update-status="updateStatus" 
        @reorder="reorderWaybills" 
      />
    </div>
  </div>
</template>