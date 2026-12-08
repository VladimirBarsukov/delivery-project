<script setup lang="ts">
defineProps<{
  waybills: any[]
}>()

// Функция для определения цвета статуса (как в старом JS)
const getStatusColor = (status: string) => {
  const colors: Record<string, string> = {
    'created': 'secondary',
    'in_assembly': 'warning',
    'ready': 'success',
    'on_route': 'primary',
    'delivered': 'dark'
  }
  return colors[status] || 'secondary'
}

// Сообщаем родительскому компоненту, что нажата кнопка
const emit = defineEmits(['update-status'])
</script>

<template>
  <div class="table-responsive mt-4">
    <table class="table table-striped align-middle">
      <thead class="table-dark">
        <tr>
          <th>№</th>
          <th>Адрес</th>
          <th class="d-none d-md-table-cell">Получатель</th>
          <th>Статус</th>
          <th>Действия</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(w, index) in waybills" :key="w.id">
          <td>{{ index + 1 }}</td>
          <td>{{ w.address }}</td>
          <td class="d-none d-md-table-cell">{{ w.recipient_name || '—' }}</td>
          <td>
            <!-- Применяем цвет к бейджу -->
            <span :class="`badge bg-${getStatusColor(w.status)}`">
              {{ w.status_display }}
            </span>
          </td>
          <td>
            <!-- Кнопки появляются в зависимости от статуса -->
            <button 
              v-if="w.status === 'ready'" 
              class="btn btn-sm btn-primary" 
              @click="emit('update-status', w.id, 'on_route')"
            >
              Выехал
            </button>
            <button 
              v-if="w.status === 'on_route'" 
              class="btn btn-sm btn-success" 
              @click="emit('update-status', w.id, 'delivered')"
            >
              Доставлен
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>