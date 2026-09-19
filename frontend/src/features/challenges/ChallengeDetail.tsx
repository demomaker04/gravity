import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { challengesApi } from '../../api/challenges'
import { submissionsApi } from '../../api/submissions'
import CodeEditor from '../editor/CodeEditor'
import type { Challenge, ExecutionResult } from '../../types'

export default function ChallengeDetail() {
  const { slug } = useParams<{ slug: string }>()
  const [challenge, setChallenge] = useState<Challenge | null>(null)
  const [code, setCode] = useState('')
  const [result, setResult] = useState<ExecutionResult | null>(null)
  const [running, setRunning] = useState(false)
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    if (!slug) return
    challengesApi.get(slug).then(c => { setChallenge(c); setCode(c.starter_code) })
  }, [slug])

  const run = async (submit = false) => {
    if (!challenge || !slug) return
    setRunning(true)
    setSaved(false)
    try {
      const r = await challengesApi.execute(slug, code, submit ? 'submit' : 'run')
      setResult(r)
      if (submit) {
        await submissionsApi.save(r.execution_id, code)
        setSaved(true)
      }
    } finally {
      setRunning(false)
    }
  }

  if (!challenge) return <div style={{ padding: '2rem', color: '#888' }}>Loading...</div>

  const panelStyle = { background: '#111', border: '1px solid #222', borderRadius: 10, padding: '1.25rem', overflow: 'auto' as const }

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '340px 1fr 340px', gap: '1rem', padding: '1rem', height: 'calc(100vh - 50px)', boxSizing: 'border-box' as const }}>
      {/* Problem panel */}
      <div style={panelStyle}>
        <Link to="/challenges" style={{ color: '#666', fontSize: '0.8rem', textDecoration: 'none' }}>← All challenges</Link>
        <div style={{ fontSize: '0.7rem', color: '#4ade80', letterSpacing: '0.1em', marginTop: '1rem' }}>{challenge.category.toUpperCase()}</div>
        <h2 style={{ color: '#e5e5e5', margin: '0.5rem 0' }}>{String(challenge.id).padStart(2, '0')} · {challenge.title}</h2>
        <p style={{ color: '#999', fontSize: '0.875rem' }}>{challenge.description}</p>

        <h3 style={{ color: '#ccc', fontSize: '0.875rem', marginTop: '1.5rem' }}>Available tools</h3>
        <div style={{ display: 'flex', flexWrap: 'wrap' as const, gap: '0.5rem' }}>
          {(challenge.allowed_tools.length ? challenge.allowed_tools : ['llm.complete']).map(t => (
            <code key={t} style={{ background: '#1a1a1a', border: '1px solid #333', borderRadius: 4, padding: '0.15rem 0.4rem', fontSize: '0.75rem', color: '#4ade80' }}>{t}()</code>
          ))}
        </div>

        <h3 style={{ color: '#ccc', fontSize: '0.875rem', marginTop: '1.5rem' }}>Constraints</h3>
        <ul style={{ color: '#888', fontSize: '0.8rem', paddingLeft: '1.25rem', margin: 0 }}>
          {challenge.constraints.map((c, i) => <li key={i}>{c}</li>)}
        </ul>

        <h3 style={{ color: '#ccc', fontSize: '0.875rem', marginTop: '1.5rem' }}>Visible tests</h3>
        {challenge.visible_tests.map((t, i) => (
          <div key={i} style={{ display: 'flex', justifyContent: 'space-between', color: '#888', fontSize: '0.8rem', padding: '0.25rem 0' }}>
            <span>○ {t.name}</span><span>{t.points} pts</span>
          </div>
        ))}
        <div style={{ color: '#555', fontSize: '0.75rem', marginTop: '0.75rem' }}>Hidden edge cases run securely and are never sent to the browser.</div>
      </div>

      {/* Editor panel */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        <div style={{ ...panelStyle, flex: 1, display: 'flex', flexDirection: 'column', padding: '0.75rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem', padding: '0 0.25rem' }}>
            <span style={{ color: '#ccc', fontWeight: 500, fontSize: '0.875rem' }}>Python editor</span>
            <span style={{ color: '#555', fontSize: '0.75rem' }}>starter.py</span>
          </div>
          <CodeEditor value={code} onChange={setCode} />
        </div>
        <div style={{ display: 'flex', gap: '0.5rem' }}>
          <button onClick={() => setCode(challenge.starter_code)}
            style={{ background: 'transparent', border: '1px solid #333', color: '#ccc', padding: '0.5rem 1rem', borderRadius: 8, cursor: 'pointer' }}>
            Reset
          </button>
          <button onClick={() => run(false)} disabled={running}
            style={{ background: '#1a3a1a', border: '1px solid #2d5a2d', color: '#4ade80', padding: '0.5rem 1.25rem', borderRadius: 8, cursor: 'pointer', fontWeight: 600 }}>
            {running ? '...' : '▶ Run'}
          </button>
          <button onClick={() => run(true)} disabled={running}
            style={{ background: '#1a1a2e', border: '1px solid #2d2d5a', color: '#818cf8', padding: '0.5rem 1.25rem', borderRadius: 8, cursor: 'pointer', fontWeight: 600 }}>
            Submit
          </button>
        </div>
      </div>

      {/* Results panel */}
      <div style={panelStyle}>
        {!result ? (
          <div style={{ color: '#555', textAlign: 'center', marginTop: '4rem' }}>Run your solution to see results.</div>
        ) : (
          <>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
              <span style={{ color: '#e5e5e5', fontWeight: 600, fontSize: '1.1rem' }}>{result.score}/100</span>
              {saved && <span style={{ color: '#4ade80', fontSize: '0.8rem' }}>✓ Saved</span>}
            </div>
            <p style={{ color: '#999', fontSize: '0.875rem', marginBottom: '1rem' }}>{result.feedback}</p>

            {result.test_results?.map((t, i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', padding: '0.3rem 0', borderBottom: '1px solid #1a1a1a', fontSize: '0.8rem' }}>
                <span style={{ color: t.passed ? '#4ade80' : '#f87171' }}>{t.passed ? '✓' : '✗'}</span>
                <span style={{ color: '#ccc' }}>{t.name}</span>
              </div>
            ))}

            {result.breakdown && (
              <div style={{ marginTop: '1rem' }}>
                <div style={{ color: '#666', fontSize: '0.75rem', marginBottom: '0.5rem' }}>BREAKDOWN</div>
                {Object.entries(result.breakdown).map(([k, v]) => (
                  <div key={k} style={{ display: 'flex', justifyContent: 'space-between', color: '#888', fontSize: '0.8rem', padding: '0.15rem 0' }}>
                    <span>{k.replace(/_/g, ' ')}</span><span>{v}</span>
                  </div>
                ))}
              </div>
            )}

            {result.console && (result.console.stdout || result.console.stderr) && (
              <div style={{ marginTop: '1rem' }}>
                <div style={{ color: '#666', fontSize: '0.75rem', marginBottom: '0.5rem' }}>CONSOLE</div>
                <pre style={{ background: '#0a0a0a', border: '1px solid #1a1a1a', borderRadius: 6, padding: '0.75rem', fontSize: '0.75rem', color: '#aaa', overflow: 'auto', maxHeight: 200 }}>
                  {result.console.stdout || result.console.stderr}
                </pre>
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}
