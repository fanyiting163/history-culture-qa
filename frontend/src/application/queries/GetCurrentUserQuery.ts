import type { UserCo } from '../co/authCo'
import { AuthApiClient } from '../../client/AuthApiClient'

/** 查询当前登录用户。 */
export class GetCurrentUserQuery {
  private readonly apiClient: AuthApiClient

  constructor(apiClient?: AuthApiClient) {
    this.apiClient = apiClient ?? new AuthApiClient()
  }

  execute(): Promise<UserCo> {
    return this.apiClient.getCurrentUser()
  }
}
