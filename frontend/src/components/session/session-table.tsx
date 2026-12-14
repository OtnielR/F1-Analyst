import Table from "../ui/table/table";
import LapTime from "../ui/fastf1/laptime";
import type { SessionResult } from "../../types/session";
import type { Column } from "../ui/table/table";
import type { ReactNode } from "react";

type Props = {
    events: SessionResult[]
}

export default function SessionTable({ events }: Props) {
    const columns: Column<SessionResult>[] = [
        { header: "Position", accessor: "position" },
        {
            header: "Full Name",
            accessor: (e: SessionResult): ReactNode => (e.driver.full_name)
        },
        {
            header: "Team",
            accessor: (e: SessionResult): ReactNode => (e.driver.team)
        },
        {
            header: "Sector 1",
            accessor: (e: SessionResult): ReactNode => <LapTime time={e.best_lap.sector_1} isFastest={e.best_lap.is_sector_1_fastest}></LapTime>

        },
        {
            header: "Sector 2",
            accessor: (e: SessionResult): ReactNode => <LapTime time={e.best_lap.sector_2} isFastest={e.best_lap.is_sector_2_fastest}></LapTime>
        },
        {
            header: "Sector 3",
            accessor: (e: SessionResult): ReactNode => <LapTime time={e.best_lap.sector_3} isFastest={e.best_lap.is_sector_3_fastest}></LapTime>
        },
        {
            header: "Fastest Lap",
            accessor: (e: SessionResult): ReactNode => <LapTime time={e.best_lap.lap_time} isFastest={e.position === 1}></LapTime>
        }
    ]

    return <Table data={events} columns={columns}></Table>
}
