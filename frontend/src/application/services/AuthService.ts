import type { AuthCredentialCo, TokenCo, UserCo } from '../co/authCo'
import { AuthApiClient } from '../../client/AuthApiClient'
import { LoginUserCommand } from '../commands/LoginUserCommand'
import { RegisterUserCommand } from '../commands/RegisterUserCommand'
import { GetCurrentUserQuery } from '../queries/GetCurrentUserQuery'

/** 认证应用服务，编排登录、注册和当前用户查询。 */
export class AuthService {
  private readonly loginUserCommand: LoginUserCommand
  private readonly registerUserCommand: RegisterUserCommand
  private readonly getCurrentUserQuery: GetCurrentUserQuery

  constructor(apiClient?: AuthApiClient) {
    const client = apiClient ?? new AuthApiClient()
    this.loginUserCommand = new LoginUserCommand(client)
    this.registerUserCommand = new RegisterUserCommand(client)
    this.getCurrentUserQuery = new GetCurrentUserQuery(client)
  }

  loginUser(co: AuthCredentialCo): Promise<TokenCo> {
    return this.loginUserCommand.execute(co)
  }

  registerUser(co: AuthCredentialCo): Promise<TokenCo> {
    return this.registerUserCommand.execute(co)
  }

  queryCurrentUser(): Promise<UserCo> {
    return this.getCurrentUserQuery.execute()
  }
}

export const authService = new AuthService()
