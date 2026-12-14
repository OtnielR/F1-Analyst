export default function Loading() {
    return (
        <div className="flex flex-col w-full min-h-[45vh] justify-center items-center gap-3">
            <div
                role="status"
                aria-label="Loading"
                className="w-10 h-10 rounded-full border-4 border-[#F3F0FF] border-t-[#551FFF] animate-spin"
            />
            <p className="text-sm font-medium text-gray-500">Loading data...</p>
        </div>
    )
}
