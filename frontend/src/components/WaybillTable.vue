<script setup lang="ts">
import { VueDraggable } from 'vue-draggable-plus'
import { nextTick } from 'vue'

// ВОЗВРАЩАЕМ defineModel, чтобы App.vue и таблица были единым целым
const waybills = defineModel<any[]>('waybills', { required: true })
const emit = defineEmits(['update-status', 'reorder'])

const getStatusColor = (status: string) => {
  const colors: Record<string, string> = {
    'created': 'secondary', 'in_assembly': 'warning', 
    'ready': 'success', 'on_route': 'primary', 'delivered': 'dark'
  }
  return colors[status] || 'secondary'
}

const onDragEnd = async () => {
  // Ждем один тик, чтобы VueDraggable точно обновил массив waybills
  await nextTick()
  // Делаем копию массива, чтобы во время отправки на сервер он не изменился
  const newOrder = waybills.value.map(w => w.id)
  console.log("👉 Отправляем ФИНАЛЬНЫЙ порядок:", newOrder)
  emit('reorder', newOrder)
}
</script>

<template>
  <div class="table-responsive mt-4">
    <table class="table table-striped align-middle">
      <thead class="table-dark">
        <tr>
          <th style="width: 50px;"></th>
          <th>№</th>
          <th>Адрес</th>
          <th class="d-none d-md-table-cell">Получатель</th>
          <th class="d-none d-md-table-cell">Телефон</th>
          <th>Статус</th>
          <th>Действия</th>
        </tr>
      </thead>
      <VueDraggable 
        v-model="waybills" 
        tag="tbody" 
        handle=".drag-handle" 
        @end="onDragEnd"
      >
        <tr v-for="(w, index) in waybills" :key="w.id">
          <td>
            <span class="drag-handle badge bg-secondary" style="cursor: grab; user-select: none; display: inline-flex; align-items: center; 
            justify-content: center; width: 44px; height: 44px; font-size: 20px; border-radius: 8px;">☰
            </span>
          </td>
          <td>{{ index + 1 }}</td>
          <td>{{ w.address }}</td>
          <td class="d-none d-md-table-cell">{{ w.recipient_name || '—' }}</td>
          <td class="d-none d-md-table-cell">{{ w.phone || '—' }}</td>
          <td>
            <span :class="`badge bg-${getStatusColor(w.status)}`">
              {{ w.status_display }}
            </span>
          </td>
          <td>
            <button v-if="w.status === 'ready'" class="btn btn-sm btn-primary" @click="emit('update-status', w.id, 'on_route')">Выехал</button>
            <button v-if="w.status === 'on_route'" class="btn btn-sm btn-success" @click="emit('update-status', w.id, 'delivered')">Доставлен</button>
          </td>
        </tr>
      </VueDraggable>
    </table>
  </div>
</template>