import { useState, FormEvent } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { authApi } from '../../api/auth'

export default function SignIn() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const submit = async (e: FormEvent) => {
    e.preventDefault()
    setError('')
    try {
      await authApi.login(email, password)
      navigate('/dashboard')
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'Sign in failed')
    }
  }

  return (
    <div className="content">
      <div className="auth-page">
        <div className="auth-card panel">
          <div className="eyebrow">CODEFORGE · AGENTIC AI ENGINEERING PRACTICE</div>
          <h1>Welcome back</h1>
          <p>Sign in to continue your practice.</p>
          <form onSubmit={submit}>
            <label>
              Email
              <input type="email" value={email} autoComplete="email" required placeholder="you@example.com"
                onChange={e => setEmail(e.target.value)} />
            </label>
            <label>
              Password
              <input type="password" value={password} autoComplete="current-password" minLength={8} required placeholder="At least 8 characters"
                onChange={e => setPassword(e.target.value)} />
            </label>
            <button className="green-button" type="submit">Sign in</button>
            <div className="auth-error">{error}</div>
          </form>
          <p className="auth-switch">
            Don't have an account? <Link to="/signup">Sign up</Link>
          </p>
        </div>
      </div>
    </div>
  )
}
