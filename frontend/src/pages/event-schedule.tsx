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
const subtitle: string = "Information about f1 schedule"

export default function EventSchedule() {
  const [year, setYear] = useState<string>(getCurrentYear())
  const [eventSchedule, setEventSchedule] = useState<Event[]>([])
  const [season, setSeason] = useState<Season>()
  const [loading, setLoading] = useState<boolean>(true)

  useEffect(() => {
    async function fetchData() {

      const schedules: Event[] = await getEventSchedule(year)
      const season: Season = await getSeason(year)

      setSeason(season)
      setEventSchedule(schedules)
      setLoading(false)
    }

    fetchData()
  }, [year])


  return (
    <>
      <Header title={title} subtitle={subtitle}></Header>
      {season && <EventDetails season={season}></EventDetails>}

      <EventFilter year={year} setYear={setYear}></EventFilter>

      {loading ?
        <Loading /> :
        <EventTable events={eventSchedule}></EventTable>
      }

    </>
  )
}
