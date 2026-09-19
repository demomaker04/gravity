import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Layout from './components/Layout'
import ProtectedRoute from './components/ProtectedRoute'
import SignIn from './features/auth/SignIn'
import SignUp from './features/auth/SignUp'
import Dashboard from './features/dashboard/Dashboard'
import ChallengeList from './features/challenges/ChallengeList'
import ChallengeDetail from './features/challenges/ChallengeDetail'
import Progress from './features/progress/Progress'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/signin" element={<SignIn />} />
        <Route path="/signup" element={<SignUp />} />
        <Route element={<ProtectedRoute />}>
          <Route element={<Layout />}>
            <Route index element={<Navigate to="/dashboard" replace />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/challenges" element={<ChallengeList />} />
            <Route path="/challenges/:slug" element={<ChallengeDetail />} />
            <Route path="/progress" element={<Progress />} />
          </Route>
        </Route>
      </Routes>
    </BrowserRouter>
  )
}
