import ReactCountryFlag from "react-country-flag";
import DarkOverlay from "../ui/background/dark-overlay";
import type { Event } from "../../types/event";
import { getImage } from "../../api/image";

type SessionHeaderProps = {
    event: Event
}

export default function SessionHeader({ event }: SessionHeaderProps) {
    return (
        <>
            <div className="relative w-full h-54 rounded-2xl overflow-hidden">
                <img className="w-full h-full object-cover object-bottom" src={getImage(event.circuit_photo_url)} alt="" />
                <DarkOverlay />
                <div className="w-full flex  justify-between items-center absolute top-0 z-70 px-8 py-4">

                    <p className="text-2xl text-white font-semibold text-shadow-lg">{event.location}</p>

                    <div className="flex justify-center items-center gap-2">
                        <p className="text-lg text-white text-shadow-lg font-semibold">{event.country}</p>
                        <ReactCountryFlag style={{ width: "2em", height: "2em" }} countryCode={event.country_code} svg></ReactCountryFlag>
                    </div>

                </div>
            </div>
        </>
    )
}
