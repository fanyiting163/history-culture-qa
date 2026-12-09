import axios from 'axios'

export const TOKEN_STORAGE_KEY = 'hcqa_access_token'

export const http = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

http.interceptors.request.use((config) => {
  const token = localStorage.getItem(TOKEN_STORAGE_KEY)
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export interface HealthResponse {
  status: string
  service: string
  phase: string
}
