import http from '@/api/http'
import type { TokenResponseLike, User } from '@/types'

export interface RegisterPayload {
  email: string
  username: string
  password: string
  nickname: string
  fitness_goal: string
  experience_level: string
}

export async function login(email: string, password: string): Promise<TokenResponseLike> {
  const response = await http.post<TokenResponseLike>('/auth/login', { email, password })
  return response.data
}

export async function register(payload: RegisterPayload): Promise<TokenResponseLike> {
  const response = await http.post<TokenResponseLike>('/auth/register', payload)
  return response.data
}

export async function fetchCurrentUser(): Promise<User> {
  const response = await http.get<User>('/auth/me')
  return response.data
}
