import { useState, useEffect } from "react"
import { getEventSchedule } from "../api/event"
import { getSeason } from "../api/season"
import { getCurrentYear } from "../utils/date"
import Header from "../components/ui/header/header"
import EventDetails from "../components/event/event-details"
import EventFilter from "../components/event/event-filter"
import EventTable from "../components/event/event-table"
import Loading from "../components/loading/loading"
import type { Event } from "../types/event"
import type { Season } from "../types/season"

const title: string = "Event Schedule"
const subtitle: string = "Information about F1 schedule"

export default function EventSchedule() {
  const [year, setYear] = useState<string>(getCurrentYear())
  const [eventSchedule, setEventSchedule] = useState<Event[]>([])
  const [season, setSeason] = useState<Season>()
  const [loading, setLoading] = useState<boolean>(true)

  useEffect(() => {
    async function fetchData() {
      setLoading(true)
      const [schedules, seasonData]: [Event[], Season] = await Promise.all([
        getEventSchedule(year),
        getSeason(year),
      ])

      setSeason(seasonData)
      setEventSchedule(Array.isArray(schedules) ? schedules : [])
      setLoading(false)
    }

    fetchData()
  }, [year])

  return (
    <>
      <Header title={title} subtitle={subtitle} />

      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        {season && <EventDetails season={season} />}
        <EventFilter year={year} setYear={setYear} />
      </div>

      {loading ? <Loading /> : <EventTable events={eventSchedule} />}
    </>
  )
}
