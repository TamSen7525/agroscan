<template>
  <div class="result-page">
    <header class="page-header">
      <div class="header-left">
        <router-link to="/" class="btn-back">← Назад</router-link>
        <h1>{{ item?.title || 'Классификация' }}</h1>
      </div>
      <div v-if="item" :class="['status-pill', item.status]">
        {{ translateStatus(item.status) }}
      </div>
    </header>

    <div v-if="loading" class="loading">Загрузка результата...</div>
    <div v-else-if="!item" class="error">Элемент не найден</div>
    
    <div v-else class="result-container">
      <div class="viewer card">
        <div class="viewer-controls">
          <button @click="mode = 'side'" :class="{ active: mode === 'side' }">Рядом</button>
          <button @click="mode = 'original'" :class="{ active: mode === 'original' }">Оригинал</button>
          <button @click="mode = 'mask'" :class="{ active: mode === 'mask' }">Результат</button>
        </div>

        <div :class="['image-display', mode]">
          <div v-if="mode === 'side' || mode === 'original'" class="img-box bg-original">
            <span class="label">Оригинал</span>
            <img :src="item.original_image_url" alt="Original" />
          </div>
          <div v-if="mode === 'side' || mode === 'mask'" class="img-box bg-mask">
            <span class="label">Классификация</span>
            <img :src="item.result_image_url" alt="Masked" v-if="item.result_image_url" />
            <div v-else class="processing-placeholder">
              Обработка...
            </div>
          </div>
        </div>
      </div>

      <div class="info-sidebar">
        <div class="card meta-card">
          <h3>Инфо</h3>
          <p><strong>Дата:</strong> {{ formatDate(item.created_at) }}</p>
          <p><strong>Автор:</strong> {{ item.owner.email }}</p>
          <p v-if="item.team"><strong>Команда:</strong> ID {{ item.team }}</p>
          <hr />
          <a :href="item.result_image_url" target="_blank" class="btn btn-primary download-btn" download v-if="item.result_image_url">
            Скачать результат
          </a>
        </div>

        <div class="card legend-card">
          <h3>Легенда</h3>
          <ul class="legend-list">
            <li><span class="color pashnya"></span> Пашня</li>
            <li><span class="color doroga"></span> Дорога</li>
            <li><span class="color les"></span> Лесополоса</li>
            <li><span class="color zalezh"></span> Залежь</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/api'

const route = useRoute()
const item = ref(null)
const loading = ref(true)
const mode = ref('side') // 'side', 'original', 'mask'

const fetchItem = async () => {
  try {
    const res = await api.get(`classifications/${route.params.id}/`)
    item.value = res.data
  } catch (err) {
    console.error(err)
  } finally {
    loading.value = false
  }
}

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleString('ru-RU')
}

const translateStatus = (s) => {
  const maps = { pending: 'В очереди', processing: 'Обработка', done: 'Завершено', error: 'Ошибка' }
  return maps[s] || s
}

onMounted(fetchItem)
</script>

<style scoped>
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 20px;
}

.btn-back {
  text-decoration: none;
  color: var(--text-secondary);
  font-weight: 600;
}

.status-pill {
  padding: 5px 15px;
  border-radius: 20px;
  color: white;
  font-size: 13px;
  font-weight: 700;
}

.status-pill.done { background-color: var(--primary-color); }
.status-pill.processing { background-color: #f9a825; }
.status-pill.error { background-color: var(--error-color); }

.result-container {
  display: flex;
  gap: 30px;
  align-items: flex-start;
}

.viewer {
  flex: 1;
  padding: 0;
  overflow: hidden;
}

.viewer-controls {
  display: flex;
  background-color: #f8f8f8;
  border-bottom: 1px solid var(--border-color);
}

.viewer-controls button {
  flex: 1;
  padding: 12px;
  border: none;
  background: none;
  cursor: pointer;
  font-weight: 600;
  color: var(--text-secondary);
  transition: all 0.2s;
}

.viewer-controls button.active {
  background-color: white;
  color: var(--primary-color);
  box-shadow: inset 0 -2px 0 var(--primary-color);
}

.image-display {
  padding: 20px;
  background-color: #f0f0f0;
  min-height: 500px;
}

.image-display.side {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.img-box {
  position: relative;
  background-color: white;
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.img-box img {
  width: 100%;
  height: auto;
  display: block;
}

.label {
  position: absolute;
  top: 10px;
  left: 10px;
  background-color: rgba(0,0,0,0.6);
  color: white;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
}

.info-sidebar {
  width: 300px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.meta-card p {
  margin-bottom: 10px;
  font-size: 14px;
}

.download-btn {
  width: 100%;
  margin-top: 10px;
  text-align: center;
  display: inline-block;
  text-decoration: none;
}

.legend-list {
  list-style: none;
}

.legend-list li {
  display: flex;
  align-items: center;
  margin-bottom: 12px;
  font-size: 14px;
}

.color {
  width: 20px;
  height: 20px;
  margin-right: 12px;
  border-radius: 4px;
}

.pashnya { background-color: rgba(186, 225, 155, 0.8); border: 1px solid #7cb342; }
.doroga { background-color: rgba(200, 200, 200, 0.8); border: 1px solid #9e9e9e; }
.les { background-color: rgba(34, 139, 34, 0.8); border: 1px solid #1b5e20; }
.zalezh { background-color: rgba(205, 133, 63, 0.8); border: 1px solid #a1887f; }

.processing-placeholder {
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #eee;
  color: #888;
  font-weight: 600;
}
</style>
