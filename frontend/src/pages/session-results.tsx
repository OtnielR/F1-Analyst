import type { SessionResult, Session } from "../types/session"
import { useState, useEffect } from "react"
import { useParams } from "react-router-dom"
import { getSessionResults, getSession } from "../api/session"
import Header from "../components/ui/header/header"
import SessionTable from "../components/session/session-table"
import Loading from "../components/loading/loading"

type SessionParams = {
  year: string,
  round: string,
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
  const round = requiredParam(params.round, "round");
  const session = requiredParam(params.session, "session");



  useEffect(() => {
    async function fetchData() {
      const sessionResultsData: SessionResult[] = await getSessionResults(year, round, session)
      const sessionDetailsData: Session = await getSession(year, round, session)


      setSessionDetails(sessionDetailsData)
      setSessionResults(sessionResultsData)
      console.log(sessionResultsData)
      console.log(sessionDetailsData)
    }

    fetchData()

  }, [year, round, session])

  return (
    <>
      {sessionDetails ?
        <div>
          <Header title={sessionDetails.session_name} subtitle={sessionDetails.event.official_event_name}></Header>

          <SessionTable events={sessionResults}></SessionTable>
        </div>
        : <Loading></Loading>
      }

    </>
  )
}
