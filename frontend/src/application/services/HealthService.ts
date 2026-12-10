import type { HealthCo } from '../co/healthCo'
import { HealthApiClient } from '../../client/HealthApiClient'
import { GetHealthQuery } from '../queries/GetHealthQuery'

/** 健康检查应用服务。 */
export class HealthService {
  private readonly getHealthQuery: GetHealthQuery

  constructor(apiClient?: HealthApiClient) {
    this.getHealthQuery = new GetHealthQuery(apiClient ?? new HealthApiClient())
  }

  queryHealth(): Promise<HealthCo> {
    return this.getHealthQuery.execute()
  }
}

export const healthService = new HealthService()
