import { http } from './http'

export interface AuthPayload {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
}

export interface UserProfile {
  id: string
  username: string
  role: string
  created_at: string
}

export async function registerUser(payload: AuthPayload): Promise<TokenResponse> {
  const { data } = await http.post<TokenResponse>('/auth/register', payload)
  return data
}

export async function loginUser(payload: AuthPayload): Promise<TokenResponse> {
  const { data } = await http.post<TokenResponse>('/auth/login', payload)
  return data
}

export async function fetchMe(): Promise<UserProfile> {
  const { data } = await http.get<UserProfile>('/me')
  return data
}
