import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Nutrition from './pages/Nutrition'

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path='/' element={<Dashboard />} />
        <Route path='/nutrition' element={<Nutrition />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App