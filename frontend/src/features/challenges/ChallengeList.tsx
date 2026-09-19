import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { challengesApi } from '../../api/challenges'
import { submissionsApi } from '../../api/submissions'
import type { Challenge } from '../../types'

const diffColor = (d: string) =>
  d === 'easy' ? '#4ade80' : d === 'medium' ? '#facc15' : '#f87171'

export default function ChallengeList() {
  const [challenges, setChallenges] = useState<Challenge[]>([])
  const [completedIds, setCompletedIds] = useState<Set<number>>(new Set())
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('')

  useEffect(() => {
    Promise.all([challengesApi.list(), submissionsApi.list()]).then(([{ challenges }, { submissions }]) => {
      setChallenges(challenges)
      const ids = new Set(
        (submissions as any[]).filter((s: any) => s.score >= 80).map((s: any) => s.challenge_id)
      )
      setCompletedIds(ids)
    })
  }, [])

  const categories = [...new Set(challenges.map(c => c.category))]

  const filtered = challenges.filter(c => {
    const q = search.toLowerCase()
    const matchQ = !q || c.title.toLowerCase().includes(q) || c.description.toLowerCase().includes(q)
    const matchCat = !category || c.category === category
    return matchQ && matchCat
  })

  return (
    <div style={{ padding: '2rem', maxWidth: 900, margin: '0 auto' }}>
      <h1 style={{ color: '#e5e5e5', marginBottom: '0.5rem' }}>Challenges</h1>
      <p style={{ color: '#888', marginBottom: '1.5rem' }}>{challenges.length} challenges across {categories.length} categories</p>

      <div style={{ display: 'flex', gap: '1rem', marginBottom: '1.5rem' }}>
        <input
          type="search" placeholder="Search challenges..." value={search}
          onChange={e => setSearch(e.target.value)}
          style={{ flex: 1, background: '#1a1a1a', border: '1px solid #333', borderRadius: 8, padding: '0.5rem 0.75rem', color: '#e5e5e5', outline: 'none' }}
        />
        <select value={category} onChange={e => setCategory(e.target.value)}
          style={{ background: '#1a1a1a', border: '1px solid #333', borderRadius: 8, padding: '0.5rem 0.75rem', color: '#e5e5e5', outline: 'none' }}>
          <option value="">All categories</option>
          {categories.map(cat => <option key={cat} value={cat}>{cat}</option>)}
        </select>
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        {filtered.map(c => {
          const completed = completedIds.has(c.id)
          return (
            <Link key={c.slug} to={`/challenges/${c.slug}`} style={{ textDecoration: 'none' }}>
              <div style={{ background: '#111', border: `1px solid ${completed ? '#1a3a1a' : '#222'}`, borderRadius: 10, padding: '1rem 1.25rem', display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <span style={{ color: completed ? '#4ade80' : '#555', width: 20, textAlign: 'center' }}>{completed ? '✓' : '○'}</span>
                <span style={{ color: '#666', fontSize: '0.75rem', minWidth: 28 }}>{String(c.id).padStart(2, '0')}</span>
                <div style={{ flex: 1 }}>
                  <div style={{ color: '#e5e5e5', fontWeight: 500 }}>{c.title}</div>
                  <div style={{ color: '#666', fontSize: '0.8rem', marginTop: '0.2rem' }}>{c.description}</div>
                </div>
                <span style={{ color: diffColor(c.difficulty), fontSize: '0.8rem', minWidth: 48 }}>{c.difficulty}</span>
                <span style={{ color: '#555', fontSize: '0.8rem' }}>{c.estimated_time}m</span>
              </div>
            </Link>
          )
        })}
      </div>
    </div>
  )
}
