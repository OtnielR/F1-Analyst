import Sidebar from "./components/sidebar/sidebar"
import { BrowserRouter, Routes, Route } from "react-router-dom"
import Home from "./pages/home"
import EventSchedule from "./pages/event-schedule"
import EventDetails from "./pages/event-details"
import SessionResults from "./pages/session-results"


import "./App.css"

function App() {

  return (
    <>
      <BrowserRouter>
        <Sidebar >
          <div className="w-full flex flex-col gap-4 px-4 py-4">
            <Routes>
              <Route path="/" element={<Home />}></Route>
              <Route path="/event-schedule" element={<EventSchedule />}></Route>
              <Route path="/session-results/:year/:round/:session" element={<SessionResults />}></Route>
              <Route path="/event-details/:year/:round" element={<EventDetails />}></Route>
            </Routes>
          </div>
        </Sidebar>
      </BrowserRouter>
    </>
  )
}

export default App
