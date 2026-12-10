import type { AuthCredentialCo, TokenCo } from '../co/authCo'
import { AuthApiClient } from '../../client/AuthApiClient'

/** 登录命令。 */
export class LoginUserCommand {
  private readonly apiClient: AuthApiClient

  constructor(apiClient?: AuthApiClient) {
    this.apiClient = apiClient ?? new AuthApiClient()
  }

  execute(co: AuthCredentialCo): Promise<TokenCo> {
    return this.apiClient.loginUser(co)
  }
}
