<script setup lang="ts">
import { VueDraggable } from 'vue-draggable-plus'

// Используем defineModel для легального обновления данных из родителя
const waybills = defineModel<any[]>('waybills', { required: true })

const emit = defineEmits(['update-status', 'reorder'])

const getStatusColor = (status: string) => {
  const colors: Record<string, string> = {
    'created': 'secondary', 'in_assembly': 'warning', 
    'ready': 'success', 'on_route': 'primary', 'delivered': 'dark'
  }
  return colors[status] || 'secondary'
}

const onDragEnd = () => {
  // Берем актуальный порядок из waybills и отправляем наверх
  const newOrder = waybills.value.map(w => w.id)
  console.log("👉 Из таблицы уходит новый порядок ID:", newOrder)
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
          <th>Статус</th>
          <th>Действия</th>
        </tr>
      </thead>
      
      <!-- VueDraggable заменяет обычный tbody и добавляет магию перетаскивания -->
      <VueDraggable 
        v-model="waybills" 
        tag="tbody" 
        handle=".drag-handle" 
        @end="onDragEnd"
      >
        <tr v-for="(w, index) in waybills" :key="w.id">
          <td>
            <!-- Та самая иконка-ручка, за которую тянем -->
            <span class="drag-handle badge bg-secondary fs-6" style="cursor: grab; user-select: none;">
              ☰
            </span>
          </td>
          <td>{{ index + 1 }}</td>
          <td>{{ w.address }}</td>
          <td class="d-none d-md-table-cell">{{ w.recipient_name || '—' }}</td>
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