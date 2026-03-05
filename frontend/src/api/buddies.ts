import { apiGet, apiPost } from './client'
import type { BuddyResponse, BuddyCreate } from '../types/buddy'

export async function submitBuddy(token: string, body: BuddyCreate): Promise<BuddyResponse> {
  return apiPost<BuddyResponse>(`/api/buddies?token=${encodeURIComponent(token)}`, body)
}

export async function listBuddies(adminToken: string): Promise<BuddyResponse[]> {
  return apiGet<BuddyResponse[]>(`/api/buddies?token=${encodeURIComponent(adminToken)}`)
}
