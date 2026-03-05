export interface SessionResponse {
  id: string
  admin_token: string
  mentee_token: string
  buddy_token: string
  name: string | null
  created_at: string
  mentee_count: number
  buddy_count: number
}

export interface SessionCreateBody {
  name?: string
}
