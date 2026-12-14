import { FormatListSessionHorizontal, FormatListSessionVertical } from "./session-format-list"
import type { Event } from "../../types/event"

type SessionListsProps = {
    event: Event
}

export default function SessionLists({ event }: SessionListsProps) {
    return (
        <div className="flex flex-col md:flex-row gap-4">
            <div className="w-full md:w-2/3 grid grid-rows-3 gap-3">
                <FormatListSessionHorizontal
                    event={event}
                    session_name={event.session_1}
                    session_abbreviation={event.session_1_abbreviation}
                    session_date={event.session_1_date}
                />

                <FormatListSessionHorizontal
                    event={event}
                    session_name={event.session_2}
                    session_abbreviation={event.session_2_abbreviation}
                    session_date={event.session_2_date}
                />

                <FormatListSessionHorizontal
                    event={event}
                    session_name={event.session_3}
                    session_abbreviation={event.session_3_abbreviation}
                    session_date={event.session_3_date}
                />
            </div>
            <div className="w-full md:w-1/3 grid grid-cols-2 gap-3">
                <FormatListSessionVertical
                    event={event}
                    session_name={event.session_4}
                    session_abbreviation={event.session_4_abbreviation}
                    session_date={event.session_4_date}
                />

                <FormatListSessionVertical
                    event={event}
                    session_name={event.session_5}
                    session_abbreviation={event.session_5_abbreviation}
                    session_date={event.session_5_date}
                />
            </div>
        </div>
    )
}
