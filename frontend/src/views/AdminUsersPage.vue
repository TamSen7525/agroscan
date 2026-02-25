<template>
  <div class="admin-users">
    <header class="page-header">
      <h1>Управление пользователями</h1>
      <button class="btn btn-primary" @click="openModal()">+ Создать пользователя</button>
    </header>

    <div class="card">
      <table class="admin-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Email</th>
            <th>Имя</th>
            <th>Роль</th>
            <th>Статус</th>
            <th>Действия</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.email }}</td>
            <td>{{ user.first_name }} {{ user.last_name }}</td>
            <td><span :class="['role-badge', user.role]">{{ user.role }}</span></td>
            <td><span :class="user.is_active ? 'text-success' : 'text-danger'">{{ user.is_active ? 'Активен' : 'Заблокирован' }}</span></td>
            <td>
              <button class="btn-action" @click="openModal(user)">✏️</button>
              <button class="btn-action text-danger" @click="deleteUser(user.id)" v-if="user.id !== authStore.user?.id">🗑️</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Simple Modal Overlay -->
    <div v-if="showModal" class="modal-overlay">
      <div class="modal card">
        <h3>{{ editingId ? 'Редактировать' : 'Создать' }} пользователя</h3>
        <form @submit.prevent="saveUser">
          <div class="form-group">
            <label>Email</label>
            <input v-model="form.email" type="email" required />
          </div>
          <div class="form-group">
            <label>Имя</label>
            <input v-model="form.first_name" type="text" />
          </div>
          <div class="form-group">
            <label>Фамилия</label>
            <input v-model="form.last_name" type="text" />
          </div>
          <div class="form-group">
            <label>Пароль {{ editingId ? '(оставьте пустым для сохранения)' : '' }}</label>
            <input v-model="form.password" type="password" :required="!editingId" />
          </div>
          <div class="form-group">
            <label>Роль</label>
            <select v-model="form.role">
              <option value="user">User</option>
              <option value="admin">Admin</option>
            </select>
          </div>
          <div class="modal-actions">
            <button type="button" @click="showModal = false" class="btn">Отмена</button>
            <button type="submit" class="btn btn-primary">Сохранить</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import api from '@/api'
import { useAuthStore } from '@/stores/auth'

const users = ref([])
const authStore = useAuthStore()
const showModal = ref(false)
const editingId = ref(null)
const form = reactive({ email: '', first_name: '', last_name: '', password: '', role: 'user' })

const fetchUsers = async () => {
  const res = await api.get('admin/users/')
  users.value = res.data
}

const openModal = (user = null) => {
  if (user) {
    editingId.value = user.id
    form.email = user.email
    form.first_name = user.first_name
    form.last_name = user.last_name
    form.role = user.role
    form.password = ''
  } else {
    editingId.value = null
    form.email = ''
    form.first_name = ''
    form.last_name = ''
    form.role = 'user'
    form.password = ''
  }
  showModal.value = true
}

const saveUser = async () => {
  const data = { ...form }
  if (editingId.value && !data.password) delete data.password
  
  try {
    if (editingId.value) {
      await api.put(`admin/users/${editingId.value}/`, data)
    } else {
      await api.post('admin/users/', data)
    }
    showModal.value = false
    fetchUsers()
  } catch (err) {
    alert('Ошибка при сохранении')
  }
}

const deleteUser = async (id) => {
  if (confirm('Вы уверены?')) {
    await api.delete(`admin/users/${id}/`)
    fetchUsers()
  }
}

onMounted(fetchUsers)
</script>

<style scoped>
.admin-table {
  width: 100%;
  border-collapse: collapse;
}

.admin-table th, .admin-table td {
  padding: 15px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.role-badge {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
}

.role-badge.admin { background-color: #ffd54f; color: #5f4b00; }
.role-badge.user { background-color: #e0e0e0; color: #616161; }

.btn-action {
  background: none;
  border: none;
  cursor: pointer;
  margin-right: 10px;
  font-size: 16px;
}

.modal-overlay {
  position: fixed;
  top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(0,0,0,0.5);
  display: flex; align-items: center; justify-content: center;
  z-index: 1000;
}

.modal { width: 100%; max-width: 500px; }
.modal-actions { display: flex; justify-content: flex-end; gap: 10px; margin-top: 20px; }

.text-success { color: #2e7d32; }
.text-danger { color: #d32f2f; }

select { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
</style>
