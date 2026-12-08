<script setup lang="ts">
// Принимаем данные из родительского компонента (App.vue)
defineProps<{
  waybills: any[]
}>()
</script>

<template>
  <div class="table-responsive mt-4">
    <table class="table table-striped align-middle">
      <thead class="table-dark">
        <tr>
          <th>№</th>
          <th>Адрес</th>
          <th>Получатель</th>
          <th>Статус</th>
        </tr>
      </thead>
      <tbody>
        <!-- v-for — это цикл в Vue (как forEach в JS) -->
        <tr v-for="(w, index) in waybills" :key="w.id">
          <td>{{ index + 1 }}</td>
          <td>{{ w.address }}</td>
          <td>{{ w.recipient_name || '—' }}</td>
          <td>
            <span class="badge bg-secondary">{{ w.status_display }}</span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>