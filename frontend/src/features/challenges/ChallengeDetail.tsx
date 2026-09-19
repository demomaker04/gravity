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

  if (!challenge) return <div className="progress-empty">Loading...</div>

  return (
    <div className="challenge-detail-page">
      <header className="challenge-header">
        <Link className="back-link" to="/challenges">← All challenges</Link>
        <div className="eyebrow">CHALLENGE #{String(challenge.id).padStart(2, '0')}</div>
        <h1>{challenge.title}</h1>
        <p>{challenge.description}</p>
        <div className="challenge-meta"><span className={`difficulty ${challenge.difficulty}`}>{challenge.difficulty}</span><span>{challenge.category}</span><span>{challenge.estimated_time} min</span></div>
      </header>
      <div className="challenge-workbench">
      <section className="problem panel">
        <div className="problem-section"><h3>Available tools</h3>
        <div className="tool-pills">
          {(challenge.allowed_tools.length ? challenge.allowed_tools : ['llm.complete']).map(t => (
            <code key={t}>{t}()</code>
          ))}
        </div>
        </div>
        <h3>Constraints</h3>
        <ul>
          {challenge.constraints.map((c, i) => <li key={i}>{c}</li>)}
        </ul>
        <h3>Visible tests</h3>
        {challenge.visible_tests.map((t, i) => (
          <div key={i} className="test-line">
            <span>○ {t.name}</span><span>{t.points} pts</span>
          </div>
        ))}
        <div className="hidden-note">Hidden edge cases run securely and are never sent to the browser.</div>
      </section>

      <section className="editor panel workspace-editor">
          <div className="editor-head">
            <h2>Python editor</h2><span>starter.py</span>
          </div>
          <CodeEditor value={code} onChange={setCode} />
          <div className="editor-actions">
            <button className="ghost-button" onClick={() => setCode(challenge.starter_code)}>Reset</button>
            <button className="green-button" onClick={() => run(false)} disabled={running}>{running ? 'Running…' : '▶ Run'}</button>
            <button className="dark-button" onClick={() => run(true)} disabled={running}>Submit</button>
          </div>
      </section>

      <aside className="run-result panel workspace-output">
        {!result ? (
          <div className="empty-result">Run your solution to see results.</div>
        ) : (
          <>
            <div className="result-head"><strong>{result.score}/100</strong>{saved && <span className="status completed">✓ Saved</span>}
            </div>
            <p className="feedback">{result.feedback}</p>

            {result.test_results?.map((t, i) => (
              <div key={i} className="test-line"><span>{t.passed ? '✓' : '✗'} {t.name}</span>
              </div>
            ))}

            {result.breakdown && (
              <div className="breakdown">
                <div className="eyebrow">BREAKDOWN</div>
                {Object.entries(result.breakdown).map(([k, v]) => (
                  <div key={k} className="breakdown-row">
                    <span>{k.replace(/_/g, ' ')}</span><span>{v}</span>
                  </div>
                ))}
              </div>
            )}

            {result.console && (result.console.stdout || result.console.stderr) && (
              <div className="console-stream">
                <strong>CONSOLE</strong><pre>
                  {result.console.stdout || result.console.stderr}
                </pre>
              </div>
            )}
          </>
        )}
      </aside>
      </div>
    </div>
  )
}
