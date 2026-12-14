type LapTimeProps = {
    time: string
    isFastest: boolean
}

export default function LapTime({ time, isFastest }: LapTimeProps) {
    return (
        <span
            className={`tabular-nums ${
                isFastest ? "text-[#551FFF] font-semibold" : "text-gray-700"
            }`}
        >
            {time}
        </span>
    )
}
