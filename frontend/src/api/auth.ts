import { apiFetch } from './client'
import type { User } from '../types'

export const authApi = {
  signup: (email: string, password: string) =>
    apiFetch<{ user: User }>('/api/auth/signup', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),
  login: (email: string, password: string) =>
    apiFetch<{ user: User }>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),
  logout: () => apiFetch('/api/auth/logout', { method: 'POST' }),
  me: () => apiFetch<{ user: User | null }>('/api/auth/me'),
}
