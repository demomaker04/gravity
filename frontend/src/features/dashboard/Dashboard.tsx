import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { apiFetch } from '../../api/client'
import { challengesApi } from '../../api/challenges'
import { submissionsApi } from '../../api/submissions'
import { useAuth } from '../../hooks/useAuth'
import type { ProgressData, Challenge } from '../../types'

function activityDate(value: string) {
  if (!value) return '—'
  const date = new Date(value)
  if (isNaN(date.getTime())) return '—'
  const now = new Date()
  const days = Math.round((Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) - Date.UTC(date.getFullYear(), date.getMonth(), date.getDate())) / 86400000)
  if (days === 0) return 'Today'
  if (days === 1) return 'Yesterday'
  return date.toLocaleDateString(undefined, { month: 'short', day: 'numeric' })
}

export default function Dashboard() {
  const { user } = useAuth()
  const [progress, setProgress] = useState<ProgressData | null>(null)
  const [nextChallenge, setNextChallenge] = useState<Challenge | null>(null)

  useEffect(() => {
    Promise.all([
      apiFetch<ProgressData>('/api/progress'),
      challengesApi.list(),
      submissionsApi.list(),
    ]).then(([p, { challenges }, { submissions }]) => {
      setProgress(p)
      const completedIds = new Set(
        (submissions as any[]).filter((s: any) => s.score >= 80).map((s: any) => Number(s.challenge_id))
      )
      const sorted = [...challenges].sort((a, b) => a.id - b.id)
      setNextChallenge(sorted.find(c => !completedIds.has(c.id)) ?? null)
    }).catch(() => {})
  }, [])

  const greeting = user?.email ? 'Good afternoon' : 'Good afternoon'

  return (
    <div className="dashboard-page">
      <header className="dashboard-hero">
        <div>
          <div className="eyebrow">AGENTIC AI ENGINEERING PRACTICE</div>
          <h1>{greeting}</h1>
          <h2>Build your AI engineering edge.</h2>
          <p>Practice the systems, tools, and decisions real Agentic AI engineers work with.</p>
        </div>
        <span className="date">{new Date().toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' })}</span>
      </header>

      {/* Continue learning */}
      <section className="dashboard-section continue-section">
        <div className="dashboard-section-heading">
          <div>
            <span className="section-kicker">01</span>
            <h2>Continue learning</h2>
          </div>
        </div>
        {nextChallenge ? (
          <Link className="continue-card panel" to={`/challenges/${nextChallenge.slug}`}>
            <div className="continue-copy">
              <div className="eyebrow">{progress?.completed ? 'CONTINUE LEARNING' : 'START YOUR AI ENGINEERING JOURNEY'}</div>
              <h2>Agentic AI Engineer</h2>
              <h3>Challenge {String(nextChallenge.id).padStart(2, '0')} · {nextChallenge.title}</h3>
              <div className="challenge-meta-line">
                <span className={`difficulty ${nextChallenge.difficulty}`}>{nextChallenge.difficulty}</span>
                <span>{nextChallenge.category}</span>
                <span>{nextChallenge.estimated_time} min</span>
              </div>
              <p>{nextChallenge.description}</p>
            </div>
            <span className="continue-cta">{progress?.completed ? 'Continue Challenge' : 'Start Challenge'} →</span>
          </Link>
        ) : (
          <div className="continue-card panel complete-path">
            <div>
              <div className="eyebrow">PATH COMPLETE</div>
              <h2>Agentic AI Engineer path complete</h2>
              <p>You've completed all challenges in the learning path.</p>
            </div>
            <div className="continue-actions">
              <Link className="green-button" to="/progress">Review Progress →</Link>
            </div>
          </div>
        )}
      </section>

      {/* Stats */}
      <section className="dashboard-section">
        <div className="dashboard-section-heading">
          <div><span className="section-kicker">02</span><h2>Your stats</h2></div>
        </div>
        <section className="stats-grid dashboard-stats">
          {[
            ['Challenges solved', progress?.completed ?? 0],
            ['Challenges attempted', progress?.attempted ?? 0],
            ['Average score', progress?.average ?? 0],
            ['Best score', progress?.best || '—'],
          ].map(([label, value]) => (
            <div key={label as string} className="metric-card">
              <b>{value}</b><span>{label}</span>
            </div>
          ))}
        </section>
      </section>

      {/* Recent activity */}
      {progress && progress.recent.length > 0 && (
        <section className="dashboard-section">
          <div className="dashboard-section-heading">
            <div><span className="section-kicker">03</span><h2>Recent activity</h2></div>
          </div>
          <section className="panel dashboard-activity-list">
            <div className="activity-header">
              <span>Challenge</span><span>Score</span><span>Status</span><span>Date</span>
            </div>
            {progress.recent.map((item, i) => (
              <Link key={i} to={`/challenges/${item.slug}`} className="dashboard-activity">
                <strong>{item.title}</strong>
                <span>{item.score == null ? '—' : `${item.score}/100`}</span>
                <span>{item.status || 'Completed'}</span>
                <span>{activityDate(item.created_at)}</span>
              </Link>
            ))}
          </section>
        </section>
      )}
    </div>
  )
}
