<template>
  <div class="admin-teams">
    <header class="page-header">
      <h1>Управление командами</h1>
      <button class="btn btn-primary" @click="openModal()">+ Создать команду</button>
    </header>

    <div class="grid">
      <div v-for="team in teams" :key="team.id" class="card team-card">
        <div class="team-header">
          <h3>{{ team.name }}</h3>
          <div class="team-actions">
            <button class="btn-action" @click="openModal(team)">✏️</button>
            <button class="btn-action text-danger" @click="deleteTeam(team.id)">🗑️</button>
          </div>
        </div>
        <div class="team-body">
          <p class="count">👥 Участников: {{ team.members.length }}</p>
          <ul class="member-list">
            <li v-for="member in team.members.slice(0, 5)" :key="member.id">
              {{ member.email }}
            </li>
            <li v-if="team.members.length > 5" class="more">и еще {{ team.members.length - 5 }}...</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="modal-overlay">
      <div class="modal card">
        <h3>{{ editingId ? 'Редактировать' : 'Создать' }} команду</h3>
        <form @submit.prevent="saveTeam">
          <div class="form-group">
            <label>Название команды</label>
            <input v-model="form.name" type="text" required />
          </div>
          
          <div class="form-group">
            <label>Участники (ID через запятую)</label>
            <input v-model="memberIdsString" type="text" placeholder="1, 2, 5" />
            <p class="help">Введите ID пользователей из списка управления пользователями</p>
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

const teams = ref([])
const showModal = ref(false)
const editingId = ref(null)
const form = reactive({ name: '', member_ids: [] })
const memberIdsString = ref('')

const fetchTeams = async () => {
  const res = await api.get('admin/teams/')
  teams.value = res.data
}

const openModal = (team = null) => {
  if (team) {
    editingId.value = team.id
    form.name = team.name
    form.member_ids = team.members.map(m => m.id)
    memberIdsString.value = form.member_ids.join(', ')
  } else {
    editingId.value = null
    form.name = ''
    form.member_ids = []
    memberIdsString.value = ''
  }
  showModal.value = true
}

const saveTeam = async () => {
  form.member_ids = memberIdsString.value.split(',').map(s => parseInt(s.trim())).filter(n => !isNaN(n))
  
  try {
    if (editingId.value) {
      await api.put(`admin/teams/${editingId.value}/`, form)
    } else {
      await api.post('admin/teams/', form)
    }
    showModal.value = false
    fetchTeams()
  } catch (err) {
    alert('Ошибка при сохранении команды')
  }
}

const deleteTeam = async (id) => {
  if (confirm('Удалить команду?')) {
    await api.delete(`admin/teams/${id}/`)
    fetchTeams()
  }
}

onMounted(fetchTeams)
</script>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }
.team-card { padding: 20px; }
.team-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 15px; }
.count { font-size: 13px; font-weight: 600; color: var(--text-secondary); margin-bottom: 10px; }
.member-list { list-style: none; font-size: 12px; color: #666; }
.member-list li { margin-bottom: 4px; border-bottom: 1px solid #f5f5f5; padding-bottom: 2px; }
.more { font-style: italic; color: #999; }
.help { font-size: 11px; color: #888; margin-top: 5px; }
.modal-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; z-index: 1000; }
.modal { width: 100%; max-width: 500px; }
.modal-actions { display: flex; justify-content: flex-end; gap: 10px; margin-top: 20px; }
.btn-action { background: none; border: none; cursor: pointer; }
.text-danger { color: #d32f2f; }
</style>
