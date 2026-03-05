import { useState } from 'react'
import { Link } from 'react-router-dom'
import { createSession } from '../api/sessions'
import type { SessionResponse } from '../types/session'

export default function CreateSession() {
  const [name, setName] = useState('')
  const [session, setSession] = useState<SessionResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const baseUrl = window.location.origin

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      const data = await createSession(name ? { name } : undefined)
      setSession(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create session')
    } finally {
      setLoading(false)
    }
  }

  function copyLink(url: string) {
    navigator.clipboard.writeText(url)
  }

  if (session) {
    const adminUrl = `${baseUrl}/admin/${session.admin_token}`
    const menteeUrl = `${baseUrl}/form/mentee/${session.mentee_token}`
    const buddyUrl = `${baseUrl}/form/buddy/${session.buddy_token}`
    return (
      <div className="min-h-screen px-6 py-10">
        <div className="max-w-xl mx-auto">
          <Link to="/" className="text-slate-400 hover:text-white text-sm mb-6 inline-block">
            ← Back home
          </Link>
          <h2 className="text-2xl font-semibold text-white mb-2">Session created</h2>
          <p className="text-slate-400 mb-6">Share the form links with participants. Keep the admin link private.</p>
          <div className="space-y-4">
            <div>
              <label className="block text-slate-400 text-sm font-medium mb-1">Admin dashboard (save this for future use)</label>
              <div className="flex gap-2">
                <input readOnly value={adminUrl} className="flex-1 px-3 py-2 text-sm" />
                <button
                  type="button"
                  onClick={() => copyLink(adminUrl)}
                  className="px-4 py-2 rounded-lg bg-slate-800 border border-slate-700 text-slate-100 text-sm hover:bg-slate-700"
                >
                  Copy
                </button>
              </div>
            </div>
            <div>
              <label className="block text-slate-400 text-sm font-medium mb-1">Mentee form (Send this to mentees)</label>
              <div className="flex gap-2">
                <input readOnly value={menteeUrl} className="flex-1 px-3 py-2 text-sm" />
                <button
                  type="button"
                  onClick={() => copyLink(menteeUrl)}
                  className="px-4 py-2 rounded-lg bg-slate-800 border border-slate-700 text-slate-100 text-sm hover:bg-slate-700"
                >
                  Copy
                </button>
              </div>
            </div>
            <div>
              <label className="block text-slate-400 text-sm font-medium mb-1">Buddy form (Send this to buddies)</label>
              <div className="flex gap-2">
                <input readOnly value={buddyUrl} className="flex-1 px-3 py-2 text-sm" />
                <button
                  type="button"
                  onClick={() => copyLink(buddyUrl)}
                  className="px-4 py-2 rounded-lg bg-slate-800 border border-slate-700 text-slate-100 text-sm hover:bg-slate-700"
                >
                  Copy
                </button>
              </div>
            </div>
          </div>
          <p className="mt-6">
            <a href={adminUrl} className="text-emerald-400 hover:underline">Open admin dashboard →</a>
          </p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen px-6 py-10">
      <div className="max-w-md mx-auto">
        <Link to="/" className="text-slate-400 hover:text-white text-sm mb-6 inline-block">
          ← Back home
        </Link>
        <h2 className="text-2xl font-semibold text-white mb-4">Create matching session</h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-slate-400 text-sm mb-1">Session name (optional)</label>
            <input
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="e.g. Fall 2025"
              className="w-full px-3 py-2"
            />
          </div>
          {error && <p className="text-red-400 text-sm">{error}</p>}
          <button
            type="submit"
            disabled={loading}
            className="px-6 py-3 rounded-full bg-white text-black font-medium hover:bg-slate-200 disabled:opacity-50"
          >
            {loading ? 'Creating…' : 'Create session'}
          </button>
        </form>
      </div>
    </div>
  )
}
