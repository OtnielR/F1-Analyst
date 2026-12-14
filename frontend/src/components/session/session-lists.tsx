import { FormatListSessionHorizontal, FormatListSessionVertical } from "./session-format-list"
import type { Event } from "../../types/event"

type SessionListsProps = {
    event: Event
}

export default function SessionLists({ event }: SessionListsProps) {
    return (
        <>
            <div className="flex flex-row gap-4">
                <div className="w-3/4 grid grid-rows-3 gap-4">
                    <FormatListSessionHorizontal event={event} session_name={event.session_1} session_abbreviation={event.session_1_abbreviation} session_date={event.session_1_date}></FormatListSessionHorizontal>

                    <FormatListSessionHorizontal event={event} session_name={event.session_2} session_abbreviation={event.session_2_abbreviation} session_date={event.session_2_date}></FormatListSessionHorizontal>

                    <FormatListSessionHorizontal event={event} session_name={event.session_3} session_abbreviation={event.session_3_abbreviation} session_date={event.session_3_date}></FormatListSessionHorizontal>
                </div>
                <div className="w-1/4 grid grid-cols-2 gap-4">
                    <FormatListSessionVertical event={event} session_name={event.session_4} session_abbreviation={event.session_4_abbreviation} session_date={event.session_4_date}></FormatListSessionVertical>

                    <FormatListSessionVertical event={event} session_name={event.session_5} session_abbreviation={event.session_5_abbreviation} session_date={event.session_5_date}></FormatListSessionVertical>

                </div>

            </div>


        </>
    )
}
