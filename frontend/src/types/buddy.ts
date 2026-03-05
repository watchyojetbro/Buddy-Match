export interface BuddyResponse {
  id: string
  session_id: string
  name: string
  email: string | null
  languages: string[]
  country: string
  interests: string[]
  hobbies: string[]
  needs: string[]
  bio: string
  created_at: string
}

export interface BuddyCreate {
  name: string
  email?: string
  languages: string[]
  country: string
  interests: string[]
  hobbies: string[]
  needs: string[]
  bio: string
}

export interface MatchItem {
  id: string
  name: string
  email: string | null
  languages: string[]
  country: string
  interests: string[]
  hobbies: string[]
  needs: string[]
  bio: string
  created_at: string
  match_score: number
  match_explanation?: string
}
