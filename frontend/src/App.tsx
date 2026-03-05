import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Landing from './pages/Landing'
import CreateSession from './pages/CreateSession'
import MenteeForm from './pages/MenteeForm'
import BuddyForm from './pages/BuddyForm'
import AdminDashboard from './pages/AdminDashboard'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/create-session" element={<CreateSession />} />
        <Route path="/form/mentee/:token" element={<MenteeForm />} />
        <Route path="/form/buddy/:token" element={<BuddyForm />} />
        <Route path="/admin/:token" element={<AdminDashboard />} />
      </Routes>
    </BrowserRouter>
  )
}
