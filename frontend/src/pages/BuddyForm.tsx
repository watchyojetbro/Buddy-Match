import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { submitBuddy } from '../api/buddies'
import type { BuddyCreate } from '../types/buddy'

const initialBuddyForm: BuddyCreate = {
  name: '',
  email: '',
  languages: [],
  country: '',
  interests: [],
  hobbies: [],
  needs: [],
  bio: '',
}

export default function BuddyForm() {
  const { token } = useParams<{ token: string }>()
  const [form, setForm] = useState<BuddyCreate>(initialBuddyForm)
  const [submitted, setSubmitted] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const parseList = (s: string) =>
    s
      .split(/[\n,]+/)
      .map((x) => x.trim())
      .filter(Boolean)

  const update = (field: keyof BuddyCreate, value: string | string[]) => {
    setForm((prev) => ({ ...prev, [field]: value }))
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (!token) return
    setError('')
    setLoading(true)
    try {
      await submitBuddy(token, {
        ...form,
        languages: Array.isArray(form.languages) ? form.languages : parseList(String(form.languages)),
        interests: Array.isArray(form.interests) ? form.interests : parseList(String(form.interests)),
        hobbies: Array.isArray(form.hobbies) ? form.hobbies : parseList(String(form.hobbies)),
        needs: Array.isArray(form.needs) ? form.needs : parseList(String(form.needs)),
      })
      setSubmitted(true)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Submission failed')
    } finally {
      setLoading(false)
    }
  }

  if (!token) {
    return (
      <div className="min-h-screen px-6 py-10 text-red-400">
        Invalid link: missing token.
      </div>
    )
  }

  if (submitted) {
    return (
      <div className="min-h-screen px-6 py-10 flex flex-col items-center justify-center text-center max-w-lg mx-auto">
        <h2 className="text-2xl font-semibold text-white mb-3">Thank you</h2>
        <p className="text-slate-400">Your buddy profile has been saved. We'll use it to suggest matches for mentees.</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen px-6 py-10">
      <div className="max-w-lg mx-auto">
        <h2 className="text-2xl font-semibold text-white mb-2">Buddy registration</h2>
        <p className="text-slate-400 mb-6">Higher-semester student? Sign up as a buddy to be matched with new international students.</p>
        <form onSubmit={handleSubmit} className="space-y-4 p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div>
            <label className="block text-slate-400 text-sm mb-1">Name *</label>
            <input
              required
              value={form.name}
              onChange={(e) => update('name', e.target.value)}
              className="w-full px-3 py-2"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Email (optional)</label>
            <input
              type="email"
              value={form.email || ''}
              onChange={(e) => update('email', e.target.value)}
              className="w-full px-3 py-2"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Languages (comma or newline)</label>
            <textarea
              value={Array.isArray(form.languages) ? form.languages.join(', ') : form.languages}
              onChange={(e) => update('languages', e.target.value)}
              rows={2}
              className="w-full px-3 py-2 resize-none"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Country</label>
            <input
              value={form.country}
              onChange={(e) => update('country', e.target.value)}
              className="w-full px-3 py-2"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Interests</label>
            <textarea
              value={Array.isArray(form.interests) ? form.interests.join(', ') : form.interests}
              onChange={(e) => update('interests', e.target.value)}
              rows={2}
              className="w-full px-3 py-2 resize-none"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Hobbies</label>
            <textarea
              value={Array.isArray(form.hobbies) ? form.hobbies.join(', ') : form.hobbies}
              onChange={(e) => update('hobbies', e.target.value)}
              rows={2}
              className="w-full px-3 py-2 resize-none"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">I can help with (e.g. study help, events, clubs)</label>
            <textarea
              value={Array.isArray(form.needs) ? form.needs.join(', ') : form.needs}
              onChange={(e) => update('needs', e.target.value)}
              rows={2}
              className="w-full px-3 py-2 resize-none"
            />
          </div>
          <div>
            <label className="block text-slate-400 text-sm mb-1">Short bio</label>
            <textarea
              value={form.bio}
              onChange={(e) => update('bio', e.target.value)}
              rows={4}
              className="w-full px-3 py-2 resize-none"
            />
          </div>
          {error && <p className="text-red-400 text-sm">{error}</p>}
          <button
            type="submit"
            disabled={loading}
            className="px-6 py-3 rounded-full bg-white text-black font-medium hover:bg-slate-200 disabled:opacity-50"
          >
            {loading ? 'Submitting…' : 'Submit'}
          </button>
        </form>
      </div>
    </div>
  )
}
