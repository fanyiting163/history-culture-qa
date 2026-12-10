import type { HealthCo } from '../co/healthCo'
import { HealthApiClient } from '../../client/HealthApiClient'

/** 查询服务健康状态。 */
export class GetHealthQuery {
  private readonly apiClient: HealthApiClient

  constructor(apiClient?: HealthApiClient) {
    this.apiClient = apiClient ?? new HealthApiClient()
  }

  execute(): Promise<HealthCo> {
    return this.apiClient.getHealth()
  }
}
