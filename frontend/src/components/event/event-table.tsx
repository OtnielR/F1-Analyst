import Table from "../ui/table/table";
import { Link } from "react-router-dom";
import { EventFormatCountryCell } from "./event-format-cell";
import { convertRaceDate } from "../../utils/date";
import { getEventSlug } from "../../utils/slug";
import type { Event } from "../../types/event";
import type { Column } from "../ui/table/table";
import type { ReactNode } from "react";

type Props = {
    events: Event[]
}

export default function EventTable({ events }: Props) {
    const columns: Column<Event>[] = [
        {
            header: "Round",
            accessor: (e: Event): ReactNode => (
                <span className="inline-flex items-center justify-center w-7 h-7 rounded-lg bg-[#F4F4FB] text-xs font-semibold text-gray-700">
                    {e.round_number}
                </span>
            ),
        },
        {
            header: "Event",
            accessor: (e: Event): ReactNode => (
                <Link
                    className="font-medium text-gray-900 hover:text-[#551FFF] transition-colors"
                    to={`/event-details/${e.year}/${getEventSlug(e)}`}
                >
                    {e.event_name}
                </Link>
            ),
        },
        {
            header: "Country",
            accessor: (e: Event): ReactNode => <EventFormatCountryCell event={e} />,
        },
        { header: "Location", accessor: "location" },
        {
            header: "Format",
            accessor: (e: Event): ReactNode => {
                const isSprint = e.event_format !== "conventional"
                return (
                    <span
                        className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                            isSprint
                                ? "bg-[#F3F0FF] text-[#551FFF]"
                                : "bg-gray-100 text-gray-700"
                        }`}
                    >
                        {isSprint ? "Sprint" : "Normal"}
                    </span>
                )
            },
        },
        {
            header: "Date",
            accessor: (e: Event): ReactNode => (
                <span className="text-gray-600">{convertRaceDate(e.session_5_date)}</span>
            ),
        },
    ]

    return <Table data={events} columns={columns} />
}
