import { useEffect, useState } from 'react'
import { apiFetch } from '../../api/client'
import type { ProgressData } from '../../types'

export default function Progress() {
  const [data, setData] = useState<ProgressData | null>(null)

  useEffect(() => {
    apiFetch<ProgressData>('/api/progress').then(setData).catch(() => {})
  }, [])

  if (!data) return <div className="progress-empty">Loading...</div>

  return (
    <div className="progress-page">
      <header className="progress-hero"><div><div className="eyebrow">YOUR JOURNEY</div><h1>Your Progress</h1><p>Track the skills you're building.</p></div></header>
      <div className="stats-grid">
        {[
          ['Completed', data.completed],
          ['Attempted', data.attempted],
          ['Avg Score', data.average],
          ['Day Streak', data.streak],
        ].map(([label, value]) => (
          <div key={label as string} className="metric-card">
            <b>{value}</b><span>{label}</span>
          </div>
        ))}
      </div>

      <div className="section-title-row"><h2>Skill matrix</h2></div>
      <div className="panel skills-panel">
        {data.skills.map(s => (
          <div key={s.name} className="skill-row">
            <div><strong>{s.name}</strong><span>{s.completed} / {s.total}</span></div>
            <div className="skill-track"><i style={{ width: `${s.percent}%` }} /></div><b>{s.percent}%</b>
          </div>
        ))}
      </div>

      {data.recent.length > 0 && (
        <>
          <div className="section-title-row"><h2>Recent submissions</h2></div>
          <div className="panel activity-list">
            {data.recent.map((r, i) => (
              <div key={i} className="activity-row">
                <strong>{r.title}</strong><span className={r.score >= 80 ? 'completed' : 'failed'}>{r.score}/100</span><span>{r.duration_ms}ms</span><span>{r.created_at.slice(0, 10)}</span>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  )
}
