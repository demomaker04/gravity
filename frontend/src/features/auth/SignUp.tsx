import { useState, FormEvent } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { authApi } from '../../api/auth'

export default function SignUp() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [confirm, setConfirm] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const submit = async (e: FormEvent) => {
    e.preventDefault()
    setError('')
    if (password !== confirm) { setError('Passwords do not match'); return }
    try {
      await authApi.signup(email, password)
      navigate('/dashboard')
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'Sign up failed')
    }
  }

  return (
    <div className="content">
      <div className="auth-page">
        <div className="auth-card panel">
          <div className="eyebrow">CODEFORGE · AGENTIC AI ENGINEERING PRACTICE</div>
          <h1>Create your account</h1>
          <p>Start practicing real AI engineering tasks.</p>
          <form onSubmit={submit}>
            <label>
              Email
              <input type="email" value={email} autoComplete="email" required placeholder="you@example.com"
                onChange={e => setEmail(e.target.value)} />
            </label>
            <label>
              Password
              <input type="password" value={password} autoComplete="new-password" minLength={8} required placeholder="At least 8 characters"
                onChange={e => setPassword(e.target.value)} />
            </label>
            <label>
              Confirm password
              <input type="password" value={confirm} autoComplete="new-password" minLength={8} required placeholder="Repeat your password"
                onChange={e => setConfirm(e.target.value)} />
            </label>
            <button className="green-button" type="submit">Create account</button>
            <div className="auth-error">{error}</div>
          </form>
          <p className="auth-switch">
            Already have an account? <Link to="/signin">Sign in</Link>
          </p>
        </div>
      </div>
    </div>
  )
}
