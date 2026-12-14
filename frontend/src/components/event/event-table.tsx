import Table from "../ui/table/table";
import { Link } from "react-router-dom";
import { EventFormatCountryCell } from "./event-format-cell";
import { convertRaceDate } from "../../utils/date";
import type { Event } from "../../types/event";
import type { Column } from "../ui/table/table";
import type { ReactNode } from "react";


type Props = {
    events: Event[]
}

export default function EventTable({ events }: Props) {
    const columns: Column<Event>[] = [
        { header: "Round", accessor: "round_number" },
        {
            header: "Event",
            accessor: (e: Event): keyof Event | ReactNode => {
                return <Link to={`/event-details/${e.year}/${e.round_number}`}>{e.event_name}</Link>
            }
        },
        {
            header: "Country",
            accessor: (e: Event): keyof Event | ReactNode => {
                return <EventFormatCountryCell event={e}></EventFormatCountryCell>
            }
        },
        { header: "Location", accessor: "location" },
        {
            header: "Format",
            accessor: (e: Event): keyof Event | ReactNode => {
                return (e.event_format === "conventional" ? "Normal" : "Sprint")
            },
        },
        {
            header: "Date",
            accessor: (e: Event): keyof Event | ReactNode | string => {
                return convertRaceDate(e.session_5_date)
            }
        }
    ]

    return <Table data={events} columns={columns}></Table>
}
