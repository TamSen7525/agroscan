<template>
  <div :class="authStore.isAuthenticated ? 'main-layout' : 'auth-layout'">
    <Sidebar v-if="authStore.isAuthenticated" />
    <main :class="{ 'content': authStore.isAuthenticated }">
      <router-view></router-view>
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import Sidebar from '@/components/Sidebar.vue'

const authStore = useAuthStore()
</script>
