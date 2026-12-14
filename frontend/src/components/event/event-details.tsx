import SeasonStat from "./season-stat"
import type { Season } from "../../types/season"
import { Calendar } from "lucide-react"

type EventDetailsProps = {
    season: Season
}

export default function EventDetails({ season }: EventDetailsProps) {
    const stats = [
        {
            icon: Calendar,
            title: "Total Event",
            stat: season.total_event,
            bgColor: "bg-[#FFF7F0]",
            iconColor: "text-[#FF6A00]",
        },
    ]

    return (
        <div className="w-full sm:w-fit min-w-[220px] bg-white border border-gray-100 shadow-xs rounded-2xl px-5 py-4">
            {stats.map((s, i) => (
                <SeasonStat
                    Icon={s.icon}
                    title={s.title}
                    stat={s.stat}
                    bgColor={s.bgColor}
                    iconColor={s.iconColor}
                    key={i}
                />
            ))}
        </div>
    )
}
