import type { AuthCredentialCo, TokenCo, UserCo } from '../application/co/authCo'
import { http } from '../api/http'

type TokenWire = {
  access_token: string
  token_type: string
}

type UserWire = {
  id: string
  username: string
  role: string
  created_at: string
}

/** 认证接口客户端，只负责 HTTP 与字段转换。 */
export class AuthApiClient {
  private readonly loginUrl = '/auth/login'
  private readonly registerUrl = '/auth/register'
  private readonly currentUserUrl = '/me'

  async loginUser(co: AuthCredentialCo): Promise<TokenCo> {
    const { data } = await http.post<TokenWire>(this.loginUrl, co)
    return { accessToken: data.access_token, tokenType: data.token_type }
  }

  async registerUser(co: AuthCredentialCo): Promise<TokenCo> {
    const { data } = await http.post<TokenWire>(this.registerUrl, co)
    return { accessToken: data.access_token, tokenType: data.token_type }
  }

  async getCurrentUser(): Promise<UserCo> {
    const { data } = await http.get<UserWire>(this.currentUserUrl)
    return {
      id: data.id,
      username: data.username,
      role: data.role,
      createdAt: data.created_at,
    }
  }
}
