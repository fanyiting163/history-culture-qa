import type { HealthCo } from '../application/co/healthCo'
import { http } from '../api/http'

/** 健康检查接口客户端。 */
export class HealthApiClient {
  private readonly healthUrl = '/health'

  async getHealth(): Promise<HealthCo> {
    const { data } = await http.get<HealthCo>(this.healthUrl)
    return data
  }
}
