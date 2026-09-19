import { useState } from 'react'
import { Outlet, NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'

export default function Layout() {
  const { user, signOut } = useAuth()
  const navigate = useNavigate()
  const [mobileOpen, setMobileOpen] = useState(false)
  const [lightTheme, setLightTheme] = useState(true)

  const toggleTheme = () => {
    const next = !lightTheme
    setLightTheme(next)
    document.body.dataset.codeforgeTheme = next ? 'light' : 'dark'
  }

  const handleSignOut = async () => {
    await signOut()
    navigate('/signin')
  }

  return (
    <div className="app-shell">
      <div className="main-content">
        <header className="topbar">
          <NavLink className="brand" to="/dashboard" aria-label="CodeForge dashboard">
            <span className="brand-mark">◇</span>
            <span>CodeForge</span>
          </NavLink>
          <nav className="global-nav" aria-label="Primary navigation">
            <NavLink to="/dashboard" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Learn</NavLink>
            <NavLink to="/challenges" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Challenges</NavLink>
            <a className="nav-item" href="#interviews">Interviews</a>
            <a className="nav-item" href="#discuss">Community</a>
          </nav>
          <div className="top-actions">
            <NavLink className="utility-link" to="/progress">Progress</NavLink>
            <a className="utility-link" href="#settings">Profile</a>
            <button className="icon-button" type="button" title="Search" aria-label="Search">⌕</button>
            <button className="theme-toggle" type="button" onClick={toggleTheme} aria-label="Toggle light and dark theme">☀ / ☾</button>
            {user && (
              <>
                <span className="auth-email">{user.email}</span>
                <button className="auth-button" onClick={handleSignOut}>Sign out</button>
              </>
            )}
            {!user && (
              <>
                <NavLink className="auth-button" to="/signin">Sign in</NavLink>
                <NavLink className="auth-button primary" to="/signup">Create account</NavLink>
              </>
            )}
            <button className="mobile-menu-button" type="button" onClick={() => setMobileOpen(value => !value)} aria-label="Open navigation" aria-expanded={mobileOpen}>☰</button>
          </div>
        </header>
        {mobileOpen && (
          <nav className="mobile-nav" aria-label="Mobile navigation">
            <NavLink to="/dashboard" className="nav-item" onClick={() => setMobileOpen(false)}>Learn</NavLink>
            <NavLink to="/challenges" className="nav-item" onClick={() => setMobileOpen(false)}>Challenges</NavLink>
            <NavLink to="/progress" className="nav-item" onClick={() => setMobileOpen(false)}>Progress</NavLink>
            <a className="nav-item" href="#interviews">Interviews</a>
            <a className="nav-item" href="#discuss">Community</a>
          </nav>
        )}
        <div className="content">
          <Outlet />
        </div>
      </div>
    </div>
  )
}
