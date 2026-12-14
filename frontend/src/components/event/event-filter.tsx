import type { Dispatch, SetStateAction } from "react"

type EventFilterProps = {
    year: string
    setYear: Dispatch<SetStateAction<string>>
}

const YEARS = ["2026", "2025", "2024", "2023", "2022"]

export default function EventFilter({ year, setYear }: EventFilterProps) {
    return (
        <div className="w-full sm:w-48">
            <label
                htmlFor="season-year"
                className="block mb-1.5 text-xs font-semibold uppercase tracking-wider text-gray-500"
            >
                Season Year
            </label>
            <select
                id="season-year"
                value={year}
                onChange={(e) => setYear(e.target.value)}
                className="block w-full px-4 py-2.5 bg-white border border-gray-200 text-gray-900 text-sm font-medium rounded-xl shadow-xs focus:outline-none focus:ring-2 focus:ring-[#551FFF]/30 focus:border-[#551FFF] cursor-pointer"
            >
                {YEARS.map((y) => (
                    <option key={y} value={y}>
                        {y}
                    </option>
                ))}
            </select>
        </div>
    )
}
