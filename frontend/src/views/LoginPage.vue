<template>
  <div class="auth-card card">
    <h2>Вход в АгроСкан</h2>
    <p class="subtitle">Введите данные для доступа к платформе</p>
    
    <form @submit.prevent="handleLogin">
      <div class="form-group">
        <label>Email</label>
        <input v-model="email" type="email" placeholder="email@example.com" required />
      </div>
      
      <div class="form-group">
        <label>Пароль</label>
        <input v-model="password" type="password" placeholder="••••••••" required />
      </div>
      
      <p v-if="authStore.error" class="error-msg">{{ authStore.error }}</p>
      
      <button type="submit" class="btn btn-primary w-full" :disabled="authStore.loading">
        {{ authStore.loading ? 'Вход...' : 'Войти' }}
      </button>
    </form>
    
    <p class="footer-link">
      Нет аккаунта? <router-link to="/register">Зарегистрироваться</router-link>
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const authStore = useAuthStore()
const router = useRouter()

const handleLogin = async () => {
  try {
    await authStore.login(email.value, password.value)
    router.push('/')
  } catch (err) {
    // handled in store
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
