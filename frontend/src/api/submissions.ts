import { apiFetch } from './client'

export const submissionsApi = {
  list: () => apiFetch<{ submissions: unknown[] }>('/api/submissions'),
  save: (execution_id: string, code: string) =>
    apiFetch('/api/submissions', {
      method: 'POST',
      body: JSON.stringify({ execution_id, code }),
    }),
}
