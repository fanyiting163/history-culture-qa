import { ref } from 'vue'
import type { HealthCo } from '../application/co/healthCo'
import { healthService } from '../application/services/HealthService'

export function useHealth() {
  const health = ref<HealthCo | null>(null)
  const errorMessage = ref('')

  async function loadHealth(): Promise<void> {
    errorMessage.value = ''
    try {
      health.value = await healthService.queryHealth()
    } catch {
      errorMessage.value = '后端未启动。在 backend 目录运行 uvicorn 后再刷新。'
    }
  }

  return { health, errorMessage, loadHealth }
}
