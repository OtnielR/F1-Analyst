import Table from "../ui/table/table";
import LapTime from "../ui/fastf1/laptime";
import type { SessionResult } from "../../types/session";
import type { Column } from "../ui/table/table";
import type { ReactNode } from "react";

type Props = {
    events: SessionResult[]
    sessionIdentifier?: string
}

function parseGapSeconds(gap: string | null | undefined): number | null {
    if (!gap) return null;
    const trimmed = gap.trim();
    if (trimmed === "Leader" || trimmed === "0" || trimmed === "0.000") {
        return 0;
    }
    if (!trimmed.startsWith("+") || /lap/i.test(trimmed)) {
        return null;
    }

    const body = trimmed.slice(1).trim();
    const parts = body.split(":");
    if (parts.length === 1) {
        const secs = Number(parts[0]);
        return Number.isFinite(secs) ? secs : null;
    }
    if (parts.length === 2) {
        const mins = Number(parts[0]);
        const secs = Number(parts[1]);
        return Number.isFinite(mins) && Number.isFinite(secs) ? mins * 60 + secs : null;
    }
    if (parts.length === 3) {
        const hrs = Number(parts[0]);
        const mins = Number(parts[1]);
        const secs = Number(parts[2]);
        return Number.isFinite(hrs) && Number.isFinite(mins) && Number.isFinite(secs)
            ? hrs * 3600 + mins * 60 + secs
            : null;
    }
    return null;
}

function formatIntervalSeconds(seconds: number): string {
    if (seconds < 0) return "-";
    const totalMs = Math.round(seconds * 1000);
    const mins = Math.floor(totalMs / 60000);
    const secs = Math.floor((totalMs % 60000) / 1000);
    const millis = totalMs % 1000;
    const msStr = String(millis).padStart(3, "0");

    if (mins > 0) {
        return `+${mins}:${String(secs).padStart(2, "0")}.${msStr}`;
    }
    return `+${secs}.${msStr}`;
}

function getIntervalDisplay(
    events: SessionResult[],
    row: SessionResult
): string {
    const idx = events.indexOf(row);
    if (idx <= 0) return "-";

    const currentGap = parseGapSeconds(row.gap_to_leader);
    const prevGap = parseGapSeconds(events[idx - 1]?.gap_to_leader);
    if (currentGap === null || prevGap === null) {
        return "-";
    }
    return formatIntervalSeconds(currentGap - prevGap);
}

function renderStatusBadge(status: string | null): ReactNode {
    if (!status) {
        return <span className="text-gray-400">-</span>;
    }
    const normalized = status.toLowerCase();
    let style = "bg-red-50 text-red-600";
    if (normalized === "finished") {
        style = "bg-emerald-50 text-emerald-700";
    } else if (normalized.includes("lap")) {
        style = "bg-amber-50 text-amber-700";
    }

    return (
        <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${style}`}>
            {status}
        </span>
    );
}

export default function SessionTable({ events, sessionIdentifier = "" }: Props) {
    const id = sessionIdentifier.toUpperCase();
    const isRace = id === "R" || id === "S";
    const isQualifying = id === "Q" || id === "SQ";

    const baseColumns: Column<SessionResult>[] = [
        {
            header: "Position",
            accessor: (e: SessionResult): ReactNode => (
                <span
                    className={`inline-flex items-center justify-center w-7 h-7 rounded-lg text-xs font-semibold ${
                        e.position === 1
                            ? "bg-[#F3F0FF] text-[#551FFF]"
                            : "bg-[#F4F4FB] text-gray-700"
                    }`}
                >
                    {e.position ?? "-"}
                </span>
            ),
        },
        {
            header: "Full Name",
            accessor: (e: SessionResult): ReactNode => (
                <span className="font-medium text-gray-900">{e.driver.full_name}</span>
            ),
        },
        {
            header: "Team",
            accessor: (e: SessionResult): ReactNode => (
                <span className="text-gray-600">{e.driver.team}</span>
            ),
        },
    ];

    const raceColumns: Column<SessionResult>[] = [
        {
            header: "Time / Gap",
            accessor: (e: SessionResult): ReactNode => {
                if (e.position === 1) {
                    return (
                        <span className="tabular-nums font-semibold text-gray-900">
                            {e.total_time ?? e.gap_to_leader ?? "-"}
                        </span>
                    );
                }
                return (
                    <span className="tabular-nums text-gray-700">
                        {e.gap_to_leader ?? e.total_time ?? e.status ?? "-"}
                    </span>
                );
            },
        },
        {
            header: "Interval",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums text-gray-500">
                    {getIntervalDisplay(events, e)}
                </span>
            ),
        },
        {
            header: "Status",
            accessor: (e: SessionResult): ReactNode => renderStatusBadge(e.status),
        },
    ];

    const qualifyingColumns: Column<SessionResult>[] = [
        {
            header: "Q1",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums text-gray-700">{e.qualifying_1 ?? "-"}</span>
            ),
        },
        {
            header: "Q2",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums text-gray-700">{e.qualifying_2 ?? "-"}</span>
            ),
        },
        {
            header: "Q3",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums font-medium text-gray-900">{e.qualifying_3 ?? "-"}</span>
            ),
        },
    ];

    const practiceGapColumns: Column<SessionResult>[] = [
        {
            header: "Gap",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums text-gray-700">{e.gap_to_leader ?? "-"}</span>
            ),
        },
        {
            header: "Interval",
            accessor: (e: SessionResult): ReactNode => (
                <span className="tabular-nums text-gray-500">
                    {getIntervalDisplay(events, e)}
                </span>
            ),
        },
    ];

    const lapColumns: Column<SessionResult>[] = [
        {
            header: "Fastest Lap",
            accessor: (e: SessionResult): ReactNode => (
                <LapTime
                    time={e.best_lap?.lap_time ?? "-"}
                    isFastest={e.position === 1 && Boolean(e.best_lap?.lap_time)}
                />
            ),
        },
        {
            header: "Sector 1",
            accessor: (e: SessionResult): ReactNode => (
                <LapTime
                    time={e.best_lap?.sector_1 ?? "-"}
                    isFastest={Boolean(e.best_lap?.is_sector_1_fastest)}
                />
            ),
        },
        {
            header: "Sector 2",
            accessor: (e: SessionResult): ReactNode => (
                <LapTime
                    time={e.best_lap?.sector_2 ?? "-"}
                    isFastest={Boolean(e.best_lap?.is_sector_2_fastest)}
                />
            ),
        },
        {
            header: "Sector 3",
            accessor: (e: SessionResult): ReactNode => (
                <LapTime
                    time={e.best_lap?.sector_3 ?? "-"}
                    isFastest={Boolean(e.best_lap?.is_sector_3_fastest)}
                />
            ),
        },
    ];

    const columns: Column<SessionResult>[] = [
        ...baseColumns,
        ...(isRace
            ? raceColumns
            : isQualifying
                ? qualifyingColumns
                : practiceGapColumns),
        ...lapColumns,
    ];

    return <Table data={events} columns={columns} />;
}
