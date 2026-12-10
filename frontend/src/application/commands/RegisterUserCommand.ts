import type { AuthCredentialCo, TokenCo } from '../co/authCo'
import { AuthApiClient } from '../../client/AuthApiClient'

/** 注册命令。 */
export class RegisterUserCommand {
  private readonly apiClient: AuthApiClient

  constructor(apiClient?: AuthApiClient) {
    this.apiClient = apiClient ?? new AuthApiClient()
  }

  execute(co: AuthCredentialCo): Promise<TokenCo> {
    return this.apiClient.registerUser(co)
  }
}
