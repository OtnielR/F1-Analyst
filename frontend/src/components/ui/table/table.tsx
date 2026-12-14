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
        <div className="w-full bg-white rounded-2xl border border-gray-100 shadow-xs overflow-hidden">
            <div className="w-full overflow-x-auto">
                <table className="w-full min-w-[640px] border-collapse">
                    <thead className="bg-[#F4F4FB] border-b border-gray-100">
                        <tr>
                            {columns.map((col, i) => (
                                <th
                                    className="text-left px-4 py-3.5 text-xs font-semibold uppercase tracking-wider text-gray-500 whitespace-nowrap"
                                    key={i}
                                >
                                    {col.header}
                                </th>
                            ))}
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100">
                        {data.length === 0 ? (
                            <tr>
                                <td
                                    colSpan={columns.length}
                                    className="px-4 py-8 text-center text-sm text-gray-500"
                                >
                                    No data available.
                                </td>
                            </tr>
                        ) : (
                            data.map((row, i) => (
                                <tr
                                    className="bg-white hover:bg-[#F9F8FF] transition-colors"
                                    key={i}
                                >
                                    {columns.map((col, j) => (
                                        <td
                                            className="text-left px-4 py-3.5 text-sm text-gray-700 whitespace-nowrap"
                                            key={j}
                                        >
                                            {typeof col.accessor === "function"
                                                ? col.accessor(row)
                                                : String(row[col.accessor] ?? "-")}
                                        </td>
                                    ))}
                                </tr>
                            ))
                        )}
                    </tbody>
                </table>
            </div>
        </div>
    )
}
