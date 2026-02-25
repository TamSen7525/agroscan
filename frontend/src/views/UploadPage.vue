<template>
  <div class="upload-page">
    <header class="page-header">
      <h1>Новое исследование</h1>
      <p class="subtitle">Загрузите ортофотоплан для сегментации</p>
    </header>

    <div class="card upload-card">
      <div 
        class="drop-zone" 
        :class="{ 'dragging': isDragging }"
        @dragover.prevent="isDragging = true"
        @dragleave.prevent="isDragging = false"
        @drop.prevent="handleDrop"
        @click="$refs.fileInput.click()"
      >
        <div class="zone-content" v-if="!file">
          <span class="upload-icon">📄</span>
          <p>Нажмите или перетащите файл сюда</p>
          <p class="small">JPG, PNG или TIFF (макс. 50МБ)</p>
        </div>
        <div class="file-selected" v-else>
          <span class="file-icon">🖼️</span>
          <p class="filename">{{ file.name }}</p>
          <button @click.stop="file = null" class="btn-remove">Изменить</button>
        </div>
        <input type="file" ref="fileInput" @change="handleFileChange" hidden accept="image/*" />
      </div>

      <div class="form-body">
        <div class="form-group">
          <label>Название проекта</label>
          <input v-model="title" type="text" placeholder="Участок #42, Озимая пшеница" />
        </div>

        <div class="form-group" v-if="teams.length > 0">
          <label>Поделиться с командой</label>
          <select v-model="selectedTeam">
            <option :value="null">Личный проект</option>
            <option v-for="team in teams" :key="team.id" :value="team.id">
              {{ team.name }}
            </option>
          </select>
        </div>

        <div v-if="error" class="error-msg">{{ error }}</div>

        <div v-if="uploading" class="progress-container">
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: progress + '%' }"></div>
          </div>
          <p class="progress-text">Обработка... {{ progress }}%</p>
        </div>

        <button 
          class="btn btn-primary w-full" 
          @click="upload" 
          :disabled="!file || uploading"
        >
          {{ uploading ? 'Обработка на сервере...' : 'Запустить классификацию' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api'

const file = ref(null)
const title = ref('')
const selectedTeam = ref(null)
const teams = ref([])
const isDragging = ref(false)
const uploading = ref(false)
const progress = ref(0)
const error = ref('')
const router = useRouter()

const fetchTeams = async () => {
  try {
    const res = await api.get('auth/me/')
    teams.value = res.data.teams || []
  } catch (err) {
    console.error('Failed to fetch teams', err)
  }
}

const handleFileChange = (e) => {
  file.value = e.target.files[0]
}

const handleDrop = (e) => {
  isDragging.value = false
  if (e.dataTransfer.files.length) {
    file.value = e.dataTransfer.files[0]
  }
}

const upload = async () => {
  uploading.value = true
  error.value = ''
  progress.value = 10
  
  const formData = new FormData()
  formData.append('original_image', file.value)
  if (title.value) formData.append('title', title.value)
  if (selectedTeam.value) formData.append('team', selectedTeam.value)

  try {
    const res = await api.post('classifications/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      onUploadProgress: (e) => {
        progress.value = Math.round((e.loaded * 100) / e.total) * 0.5 // 50% for upload
      }
    })
    progress.value = 100
    router.push(`/result/${res.data.id}`)
  } catch (err) {
    error.value = 'Ошибка при загрузке или обработке. Проверьте формат файла.'
  } finally {
    uploading.value = false
  }
}

onMounted(fetchTeams)
</script>

<style scoped>
.upload-card {
  max-width: 600px;
  margin: 0 auto;
}

.drop-zone {
  border: 2px dashed var(--border-color);
  padding: 40px;
  text-align: center;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
  background-color: #fafafa;
  margin-bottom: 30px;
}

.drop-zone:hover, .drop-zone.dragging {
  border-color: var(--primary-color);
  background-color: #e8f5e9;
}

.upload-icon { font-size: 48px; display: block; margin-bottom: 10px; }
.small { font-size: 12px; color: var(--text-secondary); margin-top: 5px; }

.file-selected { color: var(--primary-color); }
.file-icon { font-size: 48px; display: block; }
.filename { font-weight: 600; margin: 10px 0; }
.btn-remove { background: none; border: none; color: var(--error-color); cursor: pointer; text-decoration: underline; }

.form-body { padding: 0 10px; }
.w-full { width: 100%; margin-top: 10px; }

select {
  width: 100%;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
}

.error-msg {
  color: var(--error-color);
  margin-bottom: 15px;
  font-size: 14px;
}

.progress-container {
  margin-bottom: 20px;
}

.progress-bar {
  height: 8px;
  background-color: #eee;
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 5px;
}

.progress-fill {
  height: 100%;
  background-color: var(--primary-color);
  transition: width 0.3s;
}

.progress-text {
  font-size: 12px;
  text-align: center;
  color: var(--text-secondary);
}
</style>
