import { apiFetch } from './client'
import type { Challenge, ExecutionResult } from '../types'

export const challengesApi = {
  list: () => apiFetch<{ challenges: Challenge[] }>('/api/challenges'),
  get: (slug: string) => apiFetch<Challenge>(`/api/challenges/${slug}`),
  execute: (slug: string, code: string, mode: 'run' | 'submit') =>
    apiFetch<ExecutionResult>('/api/executions', {
      method: 'POST',
      body: JSON.stringify({ slug, code, mode }),
    }),
}
