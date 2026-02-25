import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
    {
        path: '/login',
        name: 'Login',
        component: () => import('@/views/LoginPage.vue'),
        meta: { public: true }
    },
    {
        path: '/register',
        name: 'Register',
        component: () => import('@/views/RegisterPage.vue'),
        meta: { public: true }
    },
    {
        path: '/',
        name: 'Dashboard',
        component: () => import('@/views/DashboardPage.vue'),
        meta: { requiresAuth: true }
    },
    {
        path: '/upload',
        name: 'Upload',
        component: () => import('@/views/UploadPage.vue'),
        meta: { requiresAuth: true }
    },
    {
        path: '/result/:id',
        name: 'Result',
        component: () => import('@/views/ResultPage.vue'),
        meta: { requiresAuth: true }
    },
    {
        path: '/admin/users',
        name: 'AdminUsers',
        component: () => import('@/views/AdminUsersPage.vue'),
        meta: { requiresAuth: true, requiresAdmin: true }
    },
    {
        path: '/admin/teams',
        name: 'AdminTeams',
        component: () => import('@/views/AdminTeamsPage.vue'),
        meta: { requiresAuth: true, requiresAdmin: true }
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

router.beforeEach(async (to, from, next) => {
    const auth = useAuthStore()

    if (!to.meta.public && !auth.isAuthenticated) {
        next({ name: 'Login' })
    } else if (to.meta.requiresAdmin && !auth.isAdmin) {
        next({ name: 'Dashboard' })
    } else {
        next()
    }
})

export default router
