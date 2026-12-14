import type { ReactNode } from "react"

export type Column<T> = {
    header: string
    accessor: keyof T | ((row: T) => ReactNode)
}

type TableProps<T> = {
    data: T[]
    columns: Column<T>[]
}

export default function Table<T>({ data, columns }: TableProps<T>) {
    return (
        <>
            <div className="w-full bg-white rounded-xl px-2 py-6">
                <table className="w-full">
                    <thead className="bg-[#F4F4FB] rounded-xl">
                        <tr className="h-8">
                            {columns.map((col, i) => (
                                <th className="text-left px-2 " key={i}>
                                    {col.header}
                                </th>
                            ))}
                        </tr>

                    </thead>
                    <tbody>
                        {data.map((row, i) => (
                            <tr className={`h-8 py-4 px-4 ${i % 2 == 0 ? "bg-white" : "bg-white"}`} key={i}>
                                {columns.map((col, j) => (
                                    <td className={`text-left px-2 `} key={j} >
                                        {typeof col.accessor === "function" ? col.accessor(row) : String(row[col.accessor])}
                                    </td>
                                ))}
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </>
    )
}
