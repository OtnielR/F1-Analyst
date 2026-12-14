import { convertSessionDate } from "../../utils/date"
import { getEventSlug } from "../../utils/slug"
import { Link } from "react-router-dom"
import type { Event } from "../../types/event"

type FormatSessionListProps = {
    event: Event
    session_name: string
    session_date: string
    session_abbreviation: string
}

export function FormatListSessionHorizontal({
    event,
    session_name,
    session_abbreviation,
    session_date,
}: FormatSessionListProps) {
    return (
        <Link
            to={`/session-results/${event.year}/${getEventSlug(event)}/${session_abbreviation}`}
            className="group flex flex-row w-full justify-between items-center gap-3 bg-white border border-gray-100 shadow-xs hover:border-[#551FFF]/40 hover:shadow-sm transition-all pr-4 rounded-xl overflow-hidden"
        >
            <div className="flex items-center gap-3.5 min-w-0">
                <div className="w-16 sm:w-20 shrink-0 flex justify-center items-center h-14 bg-[#551FFF] group-hover:bg-[#4614E0] transition-colors rounded-xl">
                    <p className="font-semibold text-base sm:text-lg text-white text-center">
                        {session_abbreviation}
                    </p>
                </div>
                <p className="font-medium text-sm sm:text-base text-gray-900 group-hover:text-[#551FFF] transition-colors truncate">
                    {session_name}
                </p>
            </div>
            <p className="text-xs sm:text-sm text-gray-500 shrink-0 text-right">
                {convertSessionDate(session_date)}
            </p>
        </Link>
    )
}

export function FormatListSessionVertical({
    event,
    session_name,
    session_abbreviation,
    session_date,
}: FormatSessionListProps) {
    return (
        <Link
            to={`/session-results/${event.year}/${getEventSlug(event)}/${session_abbreviation}`}
            className="group flex flex-col h-full min-h-[156px] justify-between items-center bg-white border border-gray-100 shadow-xs hover:border-[#551FFF]/40 hover:shadow-sm transition-all pb-4 rounded-xl overflow-hidden"
        >
            <div className="w-full flex justify-center items-center h-14 bg-[#551FFF] group-hover:bg-[#4614E0] transition-colors rounded-xl">
                <p className="font-semibold text-base sm:text-lg text-white text-center">
                    {session_abbreviation}
                </p>
            </div>
            <p className="px-2 text-center text-sm sm:text-base font-medium text-gray-900 group-hover:text-[#551FFF] transition-colors wrap-break-words">
                {session_name}
            </p>
            <p className="px-2 text-center text-xs sm:text-sm text-gray-500 wrap-break-words">
                {convertSessionDate(session_date)}
            </p>
        </Link>
    )
}
