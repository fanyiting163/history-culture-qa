import { ref } from 'vue'
import { fetchHealth } from '../api/health'
import type { HealthResponse } from '../api/http'

export function useHealth() {
  const health = ref<HealthResponse | null>(null)
  const errorMessage = ref('')

  async function loadHealth(): Promise<void> {
    errorMessage.value = ''
    try {
      health.value = await fetchHealth()
    } catch {
      errorMessage.value = '后端未启动。在 backend 目录运行 uvicorn 后再刷新。'
    }
  }

  return { health, errorMessage, loadHealth }
}
