import axios from 'axios'

export const TOKEN_STORAGE_KEY = 'hcqa_access_token'

export function readToken(): string | null {
  return localStorage.getItem(TOKEN_STORAGE_KEY) ?? sessionStorage.getItem(TOKEN_STORAGE_KEY)
}

export function writeToken(value: string | null, remember = true): void {
  localStorage.removeItem(TOKEN_STORAGE_KEY)
  sessionStorage.removeItem(TOKEN_STORAGE_KEY)
  if (value) {
    const storage = remember ? localStorage : sessionStorage
    storage.setItem(TOKEN_STORAGE_KEY, value)
  }
}

export const http = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

http.interceptors.request.use((config) => {
  const token = readToken()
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
