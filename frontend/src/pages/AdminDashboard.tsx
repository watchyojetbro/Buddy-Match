import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import { getSession } from '../api/sessions'
import { listMentees } from '../api/mentees'
import { listBuddies } from '../api/buddies'
import { getMenteeMatches } from '../api/admin'
import type { SessionResponse } from '../types/session'
import type { MenteeResponse } from '../types/mentee'
import type { BuddyResponse, MatchItem } from '../types/buddy'

export default function AdminDashboard() {
  const { token } = useParams<{ token: string }>()
  const [session, setSession] = useState<SessionResponse | null>(null)
  const [mentees, setMentees] = useState<MenteeResponse[]>([])
  const [buddies, setBuddies] = useState<BuddyResponse[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [selectedMenteeId, setSelectedMenteeId] = useState<string | null>(null)
  const [matches, setMatches] = useState<MatchItem[]>([])
  const [matchesLoading, setMatchesLoading] = useState(false)
  const [includeExplanation, setIncludeExplanation] = useState(false)

  useEffect(() => {
    if (!token) return
    let cancelled = false
    setError('')
    setLoading(true)
    Promise.all([
      getSession(token),
      listMentees(token),
      listBuddies(token),
    ])
      .then(([s, m, b]) => {
        if (!cancelled) {
          setSession(s)
          setMentees(m)
          setBuddies(b)
        }
      })
      .catch((err) => {
        if (!cancelled) setError(err instanceof Error ? err.message : 'Failed to load')
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => { cancelled = true }
  }, [token])

  useEffect(() => {
    if (!token || !selectedMenteeId) {
      setMatches([])
      return
    }
    setMatchesLoading(true)
    getMenteeMatches(token, selectedMenteeId, { topN: 5, includeExplanation })
      .then((res) => setMatches(res.matches))
      .catch(() => setMatches([]))
      .finally(() => setMatchesLoading(false))
  }, [token, selectedMenteeId, includeExplanation])

  if (!token) {
    return (
      <div className="min-h-screen px-6 py-10 text-red-400">
        Invalid admin link: missing token.
      </div>
    )
  }

  if (loading) {
    return (
      <div className="min-h-screen px-6 py-10 flex items-center justify-center text-slate-400">
        Loading…
      </div>
    )
  }

  if (error || !session) {
    return (
      <div className="min-h-screen px-6 py-10 text-red-400">
        {error || 'Session not found. Check that you used the correct admin link.'}
      </div>
    )
  }

  const selectedMentee = mentees.find((m) => m.id === selectedMenteeId)

  return (
    <div className="min-h-screen px-6 py-10">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl font-semibold text-white mb-2">Admin dashboard</h2>
        {session.name && <p className="text-slate-400 mb-1">Session: {session.name}</p>}
        <p className="text-slate-400 mb-6">
          <strong className="text-white">{session.mentee_count}</strong> mentees · <strong className="text-white">{session.buddy_count}</strong> buddies
        </p>

        <div className="flex flex-col md:flex-row gap-8 mb-8">
          <section className="flex-1 min-w-0">
            <h3 className="text-lg font-medium text-white mb-3">Mentees</h3>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              {mentees.length === 0 ? (
                <p className="text-slate-500 text-sm">No mentees yet.</p>
              ) : (
                <ul className="space-y-2">
                  {mentees.map((m) => (
                    <li key={m.id}>
                      <button
                        type="button"
                        onClick={() => setSelectedMenteeId(m.id)}
                        className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                          selectedMenteeId === m.id
                            ? 'bg-emerald-500/20 text-white border border-emerald-500/30'
                            : 'bg-slate-800 border border-slate-700 text-slate-200 hover:bg-slate-700'
                        }`}
                      >
                        {m.name}
                        {m.country && <span className="text-slate-500"> · {m.country}</span>}
                      </button>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </section>

          <section className="flex-1 min-w-0">
            <h3 className="text-lg font-medium text-white mb-3">Buddies</h3>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              {buddies.length === 0 ? (
                <p className="text-slate-500 text-sm">No buddies yet.</p>
              ) : (
                <ul className="space-y-1.5">
                  {buddies.map((b) => (
                    <li key={b.id} className="text-sm text-slate-300">
                      {b.name}
                      {b.country && <span className="text-slate-500"> · {b.country}</span>}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </section>
        </div>

        {selectedMenteeId && (
          <section className="p-6 rounded-xl bg-slate-900 border border-slate-800">
            <h3 className="text-lg font-medium text-white mb-3">Top matches for {selectedMentee?.name ?? 'mentee'}</h3>
            <label className="flex items-center gap-2 text-slate-400 text-sm mb-4">
              <input
                type="checkbox"
                checked={includeExplanation}
                onChange={(e) => setIncludeExplanation(e.target.checked)}
                className="rounded"
              />
              Include AI explanation
            </label>
            {matchesLoading ? (
              <p className="text-slate-500 text-sm">Loading matches…</p>
            ) : matches.length === 0 ? (
              <p className="text-slate-500 text-sm">No buddies to match yet, or no matches found.</p>
            ) : (
              <ul className="space-y-3">
                {matches.map((match, i) => (
                  <li
                    key={match.id}
                    className="p-4 rounded-lg bg-slate-900 border border-slate-800"
                  >
                    <span className="font-medium text-white">#{i + 1} {match.name}</span>
                    {match.country && <span className="text-slate-500"> · {match.country}</span>}
                    <div className="text-slate-400 text-sm mt-1">
                      Score: {typeof match.match_score === 'number' && match.match_score <= 1
                        ? `${(match.match_score * 100).toFixed(0)}%`
                        : match.match_score}
                    </div>
                    {match.match_explanation && (
                      <p className="text-slate-400 text-sm mt-2 italic">{match.match_explanation}</p>
                    )}
                  </li>
                ))}
              </ul>
            )}
          </section>
        )}
      </div>
    </div>
  )
}
