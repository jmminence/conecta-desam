import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { api, authApi, refreshTokenFlow } from '../utils/api'

export type User = {
  usuario_rut: string
  nombre_completo: string
  email: string
  rol_nombre?: string
}

type AuthState = {
  user: User | null
  accessToken: string | null
  refreshToken: string | null
  login: (rut: string, password: string) => Promise<void>
  logout: () => Promise<void>
}

export const useAuthStore = create<AuthState>()(persist(
  (set, get) => ({
    user: null,
    accessToken: null,
    refreshToken: null,
    async login(rut: string, password: string) {
      try {
        const res = await authApi.post('/api/usuarios/token/', { usuario_rut: rut, password })
        const { access, refresh, user } = res.data
        set({ accessToken: access, refreshToken: refresh, user })
      } catch (error: any) {
        console.error('Error en login store:', error)
        throw error
      }
    },
    async logout() {
      const refresh = get().refreshToken
      try {
        if (refresh) await api.post('/api/usuarios/logout/', { refresh })
      } finally {
        set({ accessToken: null, refreshToken: null, user: null })
      }
    },
  }),
  {
    name: 'conecta-auth',
    partialize: (s) => ({ accessToken: s.accessToken, refreshToken: s.refreshToken, user: s.user }),
  }
))

// Interceptor para refrescar automáticamente
refreshTokenFlow(useAuthStore)


