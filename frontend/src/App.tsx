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
          <div className="w-full min-w-0 flex flex-col gap-5 px-3 py-4 sm:px-6 sm:py-6 max-w-7xl mx-auto">
            <Routes>
              <Route path="/" element={<Home />}></Route>
              <Route path="/event-schedule" element={<EventSchedule />}></Route>
              <Route path="/session-results/:year/:slug/:session" element={<SessionResults />}></Route>
              <Route path="/event-details/:year/:slug" element={<EventDetails />}></Route>
            </Routes>
          </div>
        </Sidebar>
      </BrowserRouter>
    </>
  )
}

export default App
