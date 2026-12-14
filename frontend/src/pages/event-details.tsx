import Header from "../components/ui/header/header";
import SessionHeader from "../components/session/session-header";
import SessionLists from "../components/session/session-lists";
import TrackInfo from "../components/event/track-info";
import Loading from "../components/loading/loading";
import type { Event } from "../types/event";
import type { TrackInfoData } from "../types/track";
import { getEvent } from "../api/event";
import { getTrackDetails } from "../api/track";
import { useState, useEffect } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";

type SessionParams = {
  year: string,
  slug: string,
}

function requiredParam(value: string | undefined, name: string): string {
  if (!value) {
    throw new Error(`Missing param: ${name}`);
  }
  return value;
}

export default function EventDetails() {
  const [event, setEvent] = useState<Event>()
  const [track, setTrack] = useState<TrackInfoData | null>(null)
  const [trackLoading, setTrackLoading] = useState<boolean>(true)

  const params = useParams<SessionParams>()

  const year = requiredParam(params.year, "year")
  const slug = requiredParam(params.slug, "slug")

  useEffect(() => {
    async function fetchData() {
      setTrackLoading(true)
      const eventData = await getEvent(year, slug)
      setEvent(eventData)

      const trackData = await getTrackDetails(
        year,
        slug,
        eventData?.location
      )
      setTrack(trackData)
      setTrackLoading(false)
    }

    fetchData()
  }, [year, slug])

  return (
    <>
      {event ? (
        <div className="flex flex-col gap-5">
          <div>
            <Link
              to="/event-schedule"
              className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-medium text-gray-500 hover:text-[#551FFF] transition-colors mb-2"
            >
              <ArrowLeft className="w-4 h-4" />
              Back to Schedule
            </Link>
            <Header title={event.event_name} subtitle={event.official_event_name} />
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
            <div className="lg:col-span-7 xl:col-span-8 flex flex-col gap-6" id="left">
              <SessionHeader event={event} />
              <SessionLists event={event} />
            </div>
            <div className="lg:col-span-5 xl:col-span-4" id="right">
              <TrackInfo track={track} loading={trackLoading} />
            </div>
          </div>
        </div>
      ) : (
        <Loading />
      )}
    </>
  )
}
