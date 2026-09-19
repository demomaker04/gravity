import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { challengesApi } from '../../api/challenges'
import { submissionsApi } from '../../api/submissions'
import type { Challenge } from '../../types'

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
    <div className="challenge-page">
      <header className="hero">
        <div><div className="eyebrow">PRACTICE LIBRARY</div><h1>Challenges</h1><p>Build practical AI engineering skills through executable challenges.</p></div>
      </header>
      <div className="challenge-controls">
        <input type="search" placeholder="Search challenges..." value={search} onChange={e => setSearch(e.target.value)} />
        <select value={category} onChange={e => setCategory(e.target.value)}>
          <option value="">All categories</option>{categories.map(cat => <option key={cat} value={cat}>{cat}</option>)}
        </select>
      </div>
      <div className="challenge-list">
        {filtered.map(c => {
          const completed = completedIds.has(c.id)
          return (
            <Link key={c.slug} to={`/challenges/${c.slug}`} className={`challenge-row${completed ? ' challenge-completed' : ''}`}>
              <span className="challenge-status-icon">{completed ? '✓' : '○'}</span>
              <span className="challenge-number">{String(c.id).padStart(2, '0')}</span>
              <div className="challenge-main"><h3>{c.title}</h3><p>{c.description}</p><div className="challenge-tags"><span>{c.category}</span></div></div>
              <span className={`difficulty ${c.difficulty}`}>{c.difficulty}</span>
              <span className="time">{c.estimated_time} min</span>
            </Link>
          )
        })}
      </div>
    </div>
  )
}
