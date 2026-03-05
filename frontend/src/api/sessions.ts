import { apiGet, apiPost } from './client'
import type { SessionResponse, SessionCreateBody } from '../types/session'

export async function createSession(body?: SessionCreateBody): Promise<SessionResponse> {
  return apiPost<SessionResponse>('/api/sessions', body ?? {})
}

export async function getSession(token: string): Promise<SessionResponse> {
  return apiGet<SessionResponse>(`/api/sessions/${encodeURIComponent(token)}`)
}
