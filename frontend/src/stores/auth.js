import { defineStore } from 'pinia'
import api from '@/api'

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: null,
        loading: false,
        error: null,
        accessToken: localStorage.getItem('access_token'),
        refreshToken: localStorage.getItem('refresh_token')
    }),

    getters: {
        isAuthenticated: (state) => !!state.accessToken,
        isAdmin: (state) => state.user?.role === 'admin'
    },

    actions: {
        async login(email, password) {
            this.loading = true
            this.error = null
            try {
                const res = await api.post('auth/login/', { email, password })
                this.accessToken = res.data.access
                this.refreshToken = res.data.refresh
                localStorage.setItem('access_token', this.accessToken)
                localStorage.setItem('refresh_token', this.refreshToken)
                await this.fetchUser()
            } catch (err) {
                this.error = err.response?.data?.detail || 'Ошибка авторизации'
                throw err
            } finally {
                this.loading = false
            }
        },

        async register(data) {
            this.loading = true
            this.error = null
            try {
                await api.post('auth/register/', data)
            } catch (err) {
                this.error = 'Ошибка регистрации'
                throw err
            } finally {
                this.loading = false
            }
        },

        async fetchUser() {
            try {
                const res = await api.get('auth/me/')
                this.user = res.data
            } catch (err) {
                this.logout()
            }
        },

        logout() {
            this.user = null
            this.accessToken = null
            this.refreshToken = null
            localStorage.clear()
        },

        init() {
            if (this.accessToken) {
                this.fetchUser()
            }
        }
    }
})
