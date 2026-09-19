import { Outlet, NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'

export default function Layout() {
  const { user, signOut } = useAuth()
  const navigate = useNavigate()

  const handleSignOut = async () => {
    await signOut()
    navigate('/signin')
  }

  return (
    <div className="app-shell">
      <div className="main-content">
        <header className="topbar">
          <a className="brand" href="/">
            <span className="brand-mark">⌁</span>
            <span>CodeForge</span>
          </a>
          <nav className="global-nav">
            <NavLink to="/dashboard" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Dashboard</NavLink>
            <NavLink to="/challenges" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Challenges</NavLink>
            <NavLink to="/path" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Learning Path</NavLink>
            <NavLink to="/progress" className={({ isActive }) => `nav-item${isActive ? ' active' : ''}`}>Progress</NavLink>
          </nav>
          <div className="top-actions">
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
          </div>
        </header>
        <div className="content">
          <Outlet />
        </div>
      </div>
    </div>
  )
}
