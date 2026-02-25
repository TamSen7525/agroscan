<template>
  <div class="auth-card card">
    <h2>Регистрация</h2>
    <p class="subtitle">Создайте аккаунт для классификации земель</p>
    
    <form @submit.prevent="handleRegister">
      <div class="form-group">
        <label>Имя</label>
        <input v-model="form.first_name" type="text" placeholder="Иван" required />
      </div>

      <div class="form-group">
        <label>Фамилия</label>
        <input v-model="form.last_name" type="text" placeholder="Иванов" />
      </div>

      <div class="form-group">
        <label>Email</label>
        <input v-model="form.email" type="email" placeholder="ivan@example.com" required />
      </div>
      
      <div class="form-group">
        <label>Пароль</label>
        <input v-model="form.password" type="password" placeholder="Мин. 6 символов" required minlength="6" />
      </div>
      
      <p v-if="error" class="error-msg">{{ error }}</p>
      
      <button type="submit" class="btn btn-primary w-full" :disabled="loading">
        {{ loading ? 'Создание...' : 'Зарегистрироваться' }}
      </button>
    </form>
    
    <p class="footer-link">
      Уже есть аккаунт? <router-link to="/login">Войти</router-link>
    </p>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const form = reactive({
  email: '',
  password: '',
  first_name: '',
  last_name: ''
})

const loading = ref(false)
const error = ref('')
const authStore = useAuthStore()
const router = useRouter()

const handleRegister = async () => {
  loading.value = true
  error.value = ''
  try {
    await authStore.register({ ...form })
    router.push({ name: 'Login', query: { registered: '1' } })
  } catch (err) {
    error.value = err.response?.data?.email?.[0] || 'Ошибка регистрации'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-card {
  width: 100%;
  max-width: 400px;
}

h2 {
  text-align: center;
  margin-bottom: 10px;
}

.subtitle {
  text-align: center;
  color: var(--text-secondary);
  font-size: 14px;
  margin-bottom: 30px;
}

.error-msg {
  color: var(--error-color);
  font-size: 14px;
  margin-bottom: 15px;
  text-align: center;
}

.w-full {
  width: 100%;
}

.footer-link {
  margin-top: 20px;
  text-align: center;
  font-size: 14px;
}
</style>
