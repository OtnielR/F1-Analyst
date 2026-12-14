import type { LucideIcon } from "lucide-react"

type SeasonStatProps = {
    Icon: LucideIcon
    title: string
    stat: string | number
    bgColor: string
    iconColor: string
}

export default function SeasonStat({ Icon, title, stat, bgColor, iconColor }: SeasonStatProps) {
    return (
        <div className="flex flex-row items-center gap-3.5">
            <div className={`w-12 h-12 shrink-0 flex justify-center items-center rounded-2xl ${bgColor}`}>
                <Icon className={`w-5 h-5 ${iconColor}`} />
            </div>
            <div className="flex flex-col justify-center">
                <p className="text-xs font-semibold uppercase tracking-wider text-gray-400">{title}</p>
                <p className="text-xl font-bold text-gray-900">{stat}</p>
            </div>
        </div>
    )
}
