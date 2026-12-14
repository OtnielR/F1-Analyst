import SeasonStat from "./season-stat"
import type { Season } from "../../types/season"
import { MdEvent } from "react-icons/md"

type EventDetailsProps = {
    season: Season
}

export default function EventDetails({ season }: EventDetailsProps) {
    const stats = [
        { icon: MdEvent, title: "Total Event", stat: season.total_event, bgColor: "bg-[#FFF7F0]", iconColor: "text-[#FF6A00]" }
    ]

    return (
        <>
            <div className="w-1/2 bg-white rounded-xl px-6 py-4">
                {stats.map((s, i) => (
                    <SeasonStat Icon={s.icon} title={s.title} stat={s.stat} bgColor={s.bgColor} iconColor={s.iconColor} key={i}></SeasonStat>
                ))}
            </div>

        </>
    )

}
