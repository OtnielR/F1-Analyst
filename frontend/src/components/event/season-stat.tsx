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
        <>
            <div className=" flex flex-row gap-2">
                <div className={`w-12 h-12 flex justify-center items-center rounded-2xl ${bgColor}`}>
                    <Icon className={`w-4/10 h-4/10 ${iconColor}`} />
                </div>
                <div className="flex flex-col justify-between">
                    <p className="text-sm font-semibold text-gray-500">{title}</p>
                    <p className="text-md">{stat}</p>
                </div>
            </div>

        </>
    )
}
