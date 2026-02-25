<template>
  <aside class="sidebar">
    <div class="sidebar-header">
      <h1 class="logo">АгроСкан</h1>
    </div>
    
    <nav class="sidebar-nav">
      <router-link to="/" class="nav-item" exact-active-class="active">
        <span class="icon">📊</span> История
      </router-link>
      <router-link to="/upload" class="nav-item" exact-active-class="active">
        <span class="icon">📁</span> Новое фото
      </router-link>
      
      <div v-if="authStore.isAdmin" class="admin-section">
        <p class="section-title">АДМИН</p>
        <router-link to="/admin/users" class="nav-item" exact-active-class="active">
          <span class="icon">👥</span> Пользователи
        </router-link>
        <router-link to="/admin/teams" class="nav-item" exact-active-class="active">
          <span class="icon">🏢</span> Команды
        </router-link>
      </div>
    </nav>

    <div class="sidebar-footer">
      <div class="user-info">
        <p class="user-email">{{ authStore.user?.email }}</p>
        <p class="user-role">{{ authStore.user?.role?.toUpperCase() }}</p>
      </div>
      <button @click="handleLogout" class="btn-logout">Выйти</button>
    </div>
  </aside>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.sidebar-header {
  padding: 30px 20px;
  border-bottom: 1px solid var(--border-color);
}

.logo {
  font-size: 24px;
  color: var(--primary-color);
  font-weight: 800;
}

.sidebar-nav {
  padding: 20px 0;
  flex: 1;
}

.nav-item {
  display: flex;
  align-items: center;
  padding: 12px 20px;
  text-decoration: none;
  color: var(--text-secondary);
  font-weight: 500;
  transition: all 0.2s;
}

.nav-item:hover {
  background-color: #f0f4f0;
  color: var(--primary-color);
}

.nav-item.active {
  background-color: #e8f5e9;
  color: var(--primary-color);
  border-right: 4px solid var(--primary-color);
}

.icon {
  margin-right: 12px;
  font-size: 18px;
}

.admin-section {
  margin-top: 20px;
}

.section-title {
  padding: 0 20px 10px;
  font-size: 11px;
  font-weight: 700;
  color: #aaa;
  letter-spacing: 1px;
}

.sidebar-footer {
  padding: 20px;
  border-top: 1px solid var(--border-color);
}

.user-info {
  margin-bottom: 15px;
}

.user-email {
  font-size: 14px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.user-role {
  font-size: 10px;
  color: var(--primary-color);
  font-weight: 700;
}

.btn-logout {
  width: 100%;
  padding: 8px;
  background: none;
  border: 1px solid var(--error-color);
  color: var(--error-color);
  border-radius: 4px;
  cursor: pointer;
  font-weight: 600;
}

.btn-logout:hover {
  background-color: var(--error-color);
  color: white;
}
</style>
