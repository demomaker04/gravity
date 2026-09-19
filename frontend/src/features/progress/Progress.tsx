import { useEffect, useState } from 'react'
import { apiFetch } from '../../api/client'
import type { ProgressData } from '../../types'

export default function Progress() {
  const [data, setData] = useState<ProgressData | null>(null)

  useEffect(() => {
    apiFetch<ProgressData>('/api/progress').then(setData).catch(() => {})
  }, [])

  if (!data) return <div style={{ padding: '2rem', color: '#888' }}>Loading...</div>

  return (
    <div style={{ padding: '2rem', maxWidth: 700, margin: '0 auto' }}>
      <h1 style={{ color: '#e5e5e5', marginBottom: '0.5rem' }}>Your Progress</h1>
      <p style={{ color: '#888', marginBottom: '2rem' }}>Track the skills you're building.</p>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '1rem', marginBottom: '2.5rem' }}>
        {[
          ['Completed', data.completed],
          ['Attempted', data.attempted],
          ['Avg Score', data.average],
          ['Day Streak', data.streak],
        ].map(([label, value]) => (
          <div key={label as string} style={{ background: '#111', border: '1px solid #222', borderRadius: 10, padding: '1.25rem', textAlign: 'center' }}>
            <div style={{ fontSize: '1.75rem', fontWeight: 700, color: '#e5e5e5' }}>{value}</div>
            <div style={{ color: '#888', fontSize: '0.875rem', marginTop: '0.25rem' }}>{label}</div>
          </div>
        ))}
      </div>

      <h2 style={{ color: '#ccc', fontSize: '1rem', marginBottom: '1rem' }}>Skill matrix</h2>
      <div style={{ background: '#111', border: '1px solid #222', borderRadius: 10, padding: '1.25rem', display: 'flex', flexDirection: 'column', gap: '1rem', marginBottom: '2.5rem' }}>
        {data.skills.map(s => (
          <div key={s.name}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.4rem' }}>
              <span style={{ color: '#ccc', fontSize: '0.875rem' }}>{s.name}</span>
              <span style={{ color: '#666', fontSize: '0.8rem' }}>{s.completed} / {s.total}</span>
            </div>
            <div style={{ background: '#1a1a1a', borderRadius: 4, height: 6 }}>
              <div style={{ background: '#4ade80', width: `${s.percent}%`, height: '100%', borderRadius: 4, transition: 'width 0.3s' }} />
            </div>
          </div>
        ))}
      </div>

      {data.recent.length > 0 && (
        <>
          <h2 style={{ color: '#ccc', fontSize: '1rem', marginBottom: '1rem' }}>Recent submissions</h2>
          <div style={{ background: '#111', border: '1px solid #222', borderRadius: 10, overflow: 'hidden' }}>
            {data.recent.map((r, i) => (
              <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.75rem 1.25rem', borderBottom: i < data.recent.length - 1 ? '1px solid #1a1a1a' : 'none' }}>
                <span style={{ color: '#ccc', fontSize: '0.875rem' }}>{r.title}</span>
                <div style={{ display: 'flex', gap: '1.5rem', color: '#666', fontSize: '0.8rem' }}>
                  <span style={{ color: r.score >= 80 ? '#4ade80' : '#f87171' }}>{r.score}/100</span>
                  <span>{r.duration_ms}ms</span>
                  <span>{r.created_at.slice(0, 10)}</span>
                </div>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  )
}
