import { Calendar } from "lucide-react"
import { getCurrentDate } from "../../../utils/date"

type HeaderProps = {
    title: string
    subtitle: string
}

export default function Header({ title, subtitle }: HeaderProps) {
    const currentDate = getCurrentDate()

    return (
        <header className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-3 pb-2">
            <div className="flex flex-col gap-0.5 min-w-0">
                <h1 className="text-xl sm:text-2xl font-bold text-gray-900 tracking-tight truncate">
                    {title}
                </h1>
                <p className="text-sm sm:text-base text-gray-500 break-words">
                    {subtitle}
                </p>
            </div>
            <div className="inline-flex items-center self-start sm:self-auto gap-2 bg-white border border-gray-100 shadow-xs px-3.5 py-2 rounded-full text-gray-600 shrink-0">
                <Calendar className="w-4 h-4 text-[#551FFF]" />
                <span className="text-xs sm:text-sm font-medium">{currentDate}</span>
            </div>
        </header>
    )
}
