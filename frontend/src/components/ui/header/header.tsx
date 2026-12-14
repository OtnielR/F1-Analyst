import { Calendar } from "lucide-react"
import { useState, useEffect } from "react"
import { getCurrentDate } from "../../../utils/date"

type HeaderProps = {
    title: string
    subtitle: string
}

export default function Header({ title, subtitle }: HeaderProps) {
    const [currentDate, setCurrentDate] = useState<string>("")

    useEffect(() => {
        async function fetchData() {
            const date = getCurrentDate()

            setCurrentDate(date)
        }

        fetchData()

    })


    return (
        <>
            <div className=" flex justify-between items-center mb-4">
                <div className="flex flex-col">
                    <p className="text-2xl font-bold">{title}</p>
                    <p className="text-md text-gray-500">{subtitle}</p>
                </div>
                <div className=" flex items-center px-2 py-1 rounded-lg">
                    <div >
                        <Calendar className="w-2/3"></Calendar>
                    </div>
                    <div>
                        <p className="text-sm">{currentDate}</p>
                    </div>
                </div>
            </div>
        </>
    )
}
