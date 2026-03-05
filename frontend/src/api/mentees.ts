import { apiGet, apiPost } from './client'
import type { MenteeResponse, MenteeCreate } from '../types/mentee'

export async function submitMentee(token: string, body: MenteeCreate): Promise<MenteeResponse> {
  return apiPost<MenteeResponse>(`/api/mentees?token=${encodeURIComponent(token)}`, body)
}

export async function listMentees(adminToken: string): Promise<MenteeResponse[]> {
  return apiGet<MenteeResponse[]>(`/api/mentees?token=${encodeURIComponent(adminToken)}`)
}
