import { convertSessionDate } from "../../utils/date"
import { Link } from "react-router-dom"
import type { Event } from "../../types/event"

type FormatSessionListProps = {
    event: Event
    session_name: string
    session_date: string
    session_abbreviation: string
}

export function FormatListSessionHorizontal({ event, session_name, session_abbreviation, session_date }: FormatSessionListProps) {
    return (
        <>
            <div className="flex flex-row w-full justify-between items-center bg-white pr-4 rounded-xl">
                <div className="w-1/6">
                    <div className="flex justify-center items-center w-full h-14 bg-[#551FFF] rounded-xl">
                        <p className="font-semibold text-xl text-white text-center">
                            {session_abbreviation}
                        </p>

                    </div>
                </div>
                <div>
                    <Link to={`/session-results/${event.year}/${event.round_number}/${session_abbreviation}`}>
                        {session_name}
                    </Link>
                </div>
                <div>

                    <p>
                        {convertSessionDate(session_date)}

                    </p>
                </div>
            </div>

        </>
    )
}
export function FormatListSessionVertical({ event, session_name, session_abbreviation, session_date }: FormatSessionListProps) {
    return (
        <>
            <div className="flex flex-col h-full justify-between items-center bg-white  rounded-xl">
                <div className="w-full">
                    <div className="flex justify-center items-center w-full h-14 bg-[#551FFF] rounded-xl">
                        <p className=" font-semibold text-xl text-white text-center">
                            {session_abbreviation}
                        </p>

                    </div>
                </div>
                <div className="relative">
                    <Link className="flex text-center w-1/2 wrap-break-words " to={`/session-results/${event.year}/${event.round_number}/${session_abbreviation}`}>
                        {session_name}
                    </Link>
                </div>
                <div className="flex justify-center items-center">

                    <p className="text-center w-1/2 wrap-break-words">
                        {convertSessionDate(session_date)}
                    </p>
                </div>
            </div>

        </>
    )
}
