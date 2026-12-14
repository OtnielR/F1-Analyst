import type { SessionResult, Session } from "../types/session"
import { useState, useEffect } from "react"
import { Link, useParams } from "react-router-dom"
import { ArrowLeft } from "lucide-react"
import { getSessionResults, getSession } from "../api/session"
import Header from "../components/ui/header/header"
import SessionTable from "../components/session/session-table"
import Loading from "../components/loading/loading"

type SessionParams = {
  year: string,
  slug: string,
  session: string
}

function requiredParam(value: string | undefined, name: string): string {
  if (!value) {
    throw new Error(`Missing param: ${name}`);
  }
  return value;
}

export default function SessionResults() {
  const [sessionDetails, setSessionDetails] = useState<Session>()
  const [sessionResults, setSessionResults] = useState<SessionResult[]>([])

  const params = useParams<SessionParams>();

  const year = requiredParam(params.year, "year");
  const slug = requiredParam(params.slug, "slug");
  const session = requiredParam(params.session, "session");

  useEffect(() => {
    async function fetchData() {
      const [sessionResultsData, sessionDetailsData] = await Promise.all([
        getSessionResults(year, slug, session),
        getSession(year, slug, session),
      ])

      setSessionDetails(sessionDetailsData)
      setSessionResults(Array.isArray(sessionResultsData) ? sessionResultsData : [])
    }

    fetchData()
  }, [year, slug, session])

  return (
    <>
      {sessionDetails ? (
        <div className="flex flex-col gap-5">
          <div>
            <Link
              to={`/event-details/${year}/${slug}`}
              className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-medium text-gray-500 hover:text-[#551FFF] transition-colors mb-2"
            >
              <ArrowLeft className="w-4 h-4" />
              Back to Event
            </Link>
            <Header
              title={sessionDetails.session_name}
              subtitle={sessionDetails.event.official_event_name}
            />
          </div>

          <SessionTable
            events={sessionResults}
            sessionIdentifier={sessionDetails.session_identifier || session}
          />
        </div>
      ) : (
        <Loading />
      )}
    </>
  )
}
