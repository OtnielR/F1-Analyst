import ReactCountryFlag from "react-country-flag";
import type { Event } from "../../types/event"

type EventProps = {
    event: Event
}

export function EventFormatCountryCell({ event }: EventProps) {
    return (
        <div className="flex flex-row items-center gap-2.5">
            <ReactCountryFlag
                countryCode={event.country_code}
                svg
                style={{ width: "1.25rem", height: "1.25rem", borderRadius: "2px" }}
            />
            <span className="text-gray-700">{event.country}</span>
        </div>
    )
}
