export interface MenteeResponse {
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

export interface MenteeCreate {
  name: string
  email?: string
  languages: string[]
  country: string
  interests: string[]
  hobbies: string[]
  needs: string[]
  bio: string
}
