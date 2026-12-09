<script setup lang="ts">
import { ref } from 'vue'

const emit = defineEmits(['login-success'])

const username = ref('')
const password = ref('')
const error = ref('')

// Автоматически определяем хост (localhost или IP телефона)
const API_HOST = window.location.hostname;
const API_BASE = `http://${API_HOST}:8000`;

const handleLogin = async () => {
  try {
    const response = await fetch(`${API_BASE}/api/token/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: username.value,
        password: password.value
      })
    });

    if (response.ok) {
      const data = await response.json();
      localStorage.setItem('access_token', data.access);
      localStorage.setItem('refresh_token', data.refresh);
      
      emit('login-success');
    } else {
      error.value = 'Неверный логин или пароль';
    }
  } catch (err) {
    error.value = 'Ошибка сети. Сервер недоступен.';
  }
}
</script>

<template>
  <div class="card shadow-sm mx-auto mt-5" style="max-width: 400px;">
    <div class="card-body p-4">
      <h3 class="text-center mb-4">🚚 Вход для водителя</h3>
      
      <div v-if="error" class="alert alert-danger">{{ error }}</div>

      <form @submit.prevent="handleLogin">
        <div class="mb-3">
          <label class="form-label">Логин</label>
          <input v-model="username" type="text" class="form-control" required>
        </div>
        <div class="mb-3">
          <label class="form-label">Пароль</label>
          <input v-model="password" type="password" class="form-control" required>
        </div>
        <button type="submit" class="btn btn-primary w-100">Войти</button>
      </form>
    </div>
  </div>
</template>