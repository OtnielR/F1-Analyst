import ReactCountryFlag from "react-country-flag";
import type { Event } from "../../types/event"

type EventProps = {
    event: Event
}

export function EventFormatCountryCell({ event }: EventProps) {
    return (
        <>
            <div className="flex flex-row justify-left items-center gap-1">
                <div className="-translate-y-2">
                    <ReactCountryFlag countryCode={event.country_code} svg></ReactCountryFlag>
                </div>
                <p>
                    {event.country}
                </p>
            </div>

        </>
    )

}
