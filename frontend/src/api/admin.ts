import { apiGet } from './client'
import type { MatchItem } from '../types/buddy'

export interface MatchesResponse {
  mentee_id: string
  matches: MatchItem[]
}

export async function getMenteeMatches(
  adminToken: string,
  menteeId: string,
  options?: { topN?: number; includeExplanation?: boolean }
): Promise<MatchesResponse> {
  const params = new URLSearchParams()
  params.set('token', adminToken)
  if (options?.topN != null) params.set('top_n', String(options.topN))
  if (options?.includeExplanation) params.set('include_explanation', 'true')
  return apiGet<MatchesResponse>(
    `/api/admin/mentees/${encodeURIComponent(menteeId)}/matches?${params}`
  )
}
