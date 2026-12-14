import { useState } from "react";
import ReactCountryFlag from "react-country-flag";
import DarkOverlay from "../ui/background/dark-overlay";
import type { Event } from "../../types/event";
import { getImage } from "../../api/image";

type SessionHeaderProps = {
    event: Event
}

export default function SessionHeader({ event }: SessionHeaderProps) {
    const [imgError, setImgError] = useState(false)

    return (
        <div className="relative w-full h-44 sm:h-56 rounded-2xl overflow-hidden bg-gradient-to-br from-[#231942] via-[#3A2380] to-[#551FFF] shadow-xs">
            {!imgError && (
                <img
                    className="w-full h-full object-cover object-center"
                    src={getImage(event.circuit_photo_url)}
                    alt={`${event.event_name} circuit`}
                    onError={() => setImgError(true)}
                />
            )}
            <DarkOverlay />
            <div className="w-full flex flex-wrap justify-between items-center gap-2 absolute top-0 inset-x-0 z-20 px-5 sm:px-8 py-4 sm:py-5">
                <p className="text-xl sm:text-2xl text-white font-semibold drop-shadow-md">
                    {event.location}
                </p>

                <div className="flex items-center gap-2 bg-black/30 backdrop-blur-xs px-3 py-1.5 rounded-full">
                    <p className="text-sm sm:text-base text-white font-medium">
                        {event.country}
                    </p>
                    <ReactCountryFlag
                        style={{ width: "1.35em", height: "1.35em", borderRadius: "2px" }}
                        countryCode={event.country_code}
                        svg
                    />
                </div>
            </div>
        </div>
    )
}
