
type LapTimeProps = {
    time: string
    isFastest: boolean
}

export default function LapTime({ time, isFastest }: LapTimeProps) {
    return (
        <>
            <p className={`${isFastest ? "text-purple-500" : "text-black"}`}>{time}</p>
        </>
    )
}
