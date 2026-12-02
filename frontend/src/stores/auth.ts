import { computed, ref } from 'vue'
import { defineStore } from 'pinia'

import * as authApi from '@/api/auth'
import type { TokenResponseLike, User } from '@/types'

const TOKEN_KEY = 'pulsefit_token'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem(TOKEN_KEY))
  const user = ref<User | null>(null)
  const loading = ref(false)
  const isAuthenticated = computed(() => Boolean(token.value))

  function applyToken(result: TokenResponseLike): void {
    token.value = result.access_token
    localStorage.setItem(TOKEN_KEY, result.access_token)
  }

  async function login(email: string, password: string): Promise<void> {
    loading.value = true
    const result = await authApi.login(email, password).finally(() => {
      loading.value = false
    })
    applyToken(result)
  }

  async function register(payload: authApi.RegisterPayload): Promise<void> {
    loading.value = true
    const result = await authApi.register(payload).finally(() => {
      loading.value = false
    })
    applyToken(result)
  }

  async function initialize(): Promise<void> {
    if (!token.value || user.value) return
    user.value = await authApi.fetchCurrentUser()
  }

  function logout(): void {
    token.value = null
    user.value = null
    localStorage.removeItem(TOKEN_KEY)
  }

  return { token, user, loading, isAuthenticated, login, register, initialize, logout }
})
