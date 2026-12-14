import Header from "../components/ui/header/header";
import SessionHeader from "../components/session/session-header";
import SessionLists from "../components/session/session-lists";
import Loading from "../components/loading/loading";
import type { Event } from "../types/event";
import { getEvent } from "../api/event";
import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";

type SessionParams = {
  year: string,
  round: string,
}

function requiredParam(value: string | undefined, name: string): string {
  if (!value) {
    throw new Error(`Missing param: ${name}`);
  }
  return value;
}

export default function EventDetails() {
  const [event, setEvent] = useState<Event>()

  const params = useParams<SessionParams>()

  const year = requiredParam(params.year, "year")
  const round = requiredParam(params.round, "round")

  useEffect(() => {
    async function fetchData() {
      const eventData = await getEvent(year, round)

      setEvent(eventData)
      console.log(eventData)
    }

    fetchData()
  }, [year, round])

  return (
    <>
      {event ?
        <div>
          <Header title={event.event_name} subtitle={event.official_event_name}></Header>
          <div className="flex flex-col gap-4">
            <div className="flex flex-col gap-6 w-1/2" id="left">
              <SessionHeader event={event} />
              <SessionLists event={event} />
            </div>
            <div>

            </div>
          </div>
        </div>
        : <Loading></Loading>}


    </>
  )
}
