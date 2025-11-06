import axios from 'axios'
import type { StateCreator } from 'zustand'

export const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8001'

export const api = axios.create({ baseURL: API_BASE })
export const authApi = axios.create({ baseURL: API_BASE })

export function refreshTokenFlow(useAuthStore: any) {
  api.interceptors.request.use((config) => {
    const token = useAuthStore.getState().accessToken
    if (token) config.headers.Authorization = `Bearer ${token}`
    return config
  })

  api.interceptors.response.use(
    (r) => r,
    async (error) => {
      const original = error.config
      if (error.response?.status === 401 && !original._retry) {
        original._retry = true
        try {
          const refresh = useAuthStore.getState().refreshToken
          if (!refresh) throw new Error('No refresh token')
          const res = await authApi.post('/api/usuarios/token/refresh/', { refresh })
          const access = res.data.access as string
          useAuthStore.setState({ accessToken: access })
          original.headers.Authorization = `Bearer ${access}`
          return api(original)
        } catch (e) {
          useAuthStore.setState({ accessToken: null, refreshToken: null, user: null })
        }
      }
      return Promise.reject(error)
    },
  )
}


