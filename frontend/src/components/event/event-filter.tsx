import type { Dispatch, SetStateAction } from "react"

type EventFilterProps = {
    year: string
    setYear: Dispatch<SetStateAction<string>>
}

export default function EventFilter({ year, setYear }: EventFilterProps) {

    return (
        <>
            <div className="max-w-sm ">
                <p className="block mb-2.5 text-md font-medium text-heading">Year</p>
                <select value={year} onChange={(e) => setYear(e.target.value)} id="countries" className="block w-1/2 px-4 py-2 bg-neutral-secondary-medium border border-default-medium text-heading text-md rounded-xl focus:ring-brand focus:border-brand shadow-xs placeholder:text-body">
                    <option value="2026">2026</option>
                    <option value="2025">2025</option>
                    <option value="2024">2024</option>
                    <option value="2025">2023</option>
                    <option value="2022">2022</option>
                </select>
            </div>
        </>
    )
}
