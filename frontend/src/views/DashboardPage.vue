<template>
  <div class="dashboard">
    <header class="page-header">
      <div>
        <h1>История классификаций</h1>
        <p class="subtitle">Ваши проекты и результаты командной работы</p>
      </div>
      <router-link to="/upload" class="btn btn-primary">+ Новое исследование</router-link>
    </header>

    <div v-if="loading" class="loading-state">Загрузка данных...</div>
    
    <div v-else-if="items.length === 0" class="empty-state card">
      <div class="empty-icon">🌱</div>
      <h3>Пока нет данных</h3>
      <p>Загрузите свое первое аэрофото для автоматической классификации</p>
      <router-link to="/upload" class="btn btn-primary">Начать</router-link>
    </div>

    <div v-else class="grid">
      <div v-for="item in items" :key="item.id" class="item-card card" @click="$router.push(`/result/${item.id}`)">
        <div class="card-image">
          <img :src="item.result_image_url || item.original_image_url" :alt="item.title" />
          <div :class="['status-badge', item.status]">
            {{ translateStatus(item.status) }}
          </div>
        </div>
        <div class="card-content">
          <h3>{{ item.title || 'Безымянный проект' }}</h3>
          <p class="date">{{ formatDate(item.created_at) }}</p>
          <div class="meta">
            <span class="owner">👤 {{ item.owner.email }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import api from '@/api'

const items = ref([])
const loading = ref(true)

const fetchItems = async () => {
  try {
    const res = await api.get('classifications/')
    items.value = res.data
  } catch (err) {
    console.error(err)
  } finally {
    loading.value = false
  }
}

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleDateString('ru-RU', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const translateStatus = (s) => {
  const maps = { pending: 'В очереди', processing: 'Обработка', done: 'Готово', error: 'Ошибка' }
  return maps[s] || s
}

onMounted(fetchItems)
</script>

<style scoped>
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.subtitle {
  color: var(--text-secondary);
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 25px;
}

.item-card {
  padding: 0;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.2s;
}

.item-card:hover {
  transform: translateY(-5px);
}

.card-image {
  position: relative;
  height: 200px;
  background-color: #eee;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.status-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
  color: white;
}

.status-badge.done { background-color: var(--primary-color); }
.status-badge.processing { background-color: #f9a825; }
.status-badge.error { background-color: var(--error-color); }

.card-content {
  padding: 20px;
}

.card-content h3 {
  font-size: 18px;
  margin-bottom: 5px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.date {
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 15px;
}

.meta {
  font-size: 13px;
  color: var(--text-secondary);
}

.empty-state {
  text-align: center;
  padding: 100px 40px;
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 20px;
}

.empty-state h3 {
  margin-bottom: 10px;
}

.empty-state p {
  color: var(--text-secondary);
  margin-bottom: 30px;
}
</style>
