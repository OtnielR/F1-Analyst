import pandas as pd
from sqlalchemy.exc import IntegrityError

from config.db import db
from models.event import Event
from models.laps import Laps
from models.session import Session
from models.session_results import SessionResults
from service.driver_service import DriverService
from service.event_service import EventService
from service.fastf1_service import FastF1Service
from service.openf1_service import OpenF1Service
from utils.date_utils import DateUtils
from utils.path_utils import PathUtils
from utils.time_utils import TimeUtils


class SessionService:
    @staticmethod
    def get_sessions():
        return Session.query.all()

    @staticmethod
    def get_session(year: str, grand_prix: str, session_identifier: str):
        session = SessionService.create_session(year, grand_prix, session_identifier)

        return session

    @staticmethod
    def get_session_result(year: str, grand_prix: str, session_identifier: str):
        session = SessionService.create_session(year, grand_prix, session_identifier)

        existing_result = SessionResults.query.filter_by(
            session_id=session.id
        ).first()

        if existing_result is not None:
            if session_identifier.upper() in {"R", "S"}:
                has_race_timing = SessionResults.query.filter(
                    SessionResults.session_id == session.id,
                    db.or_(
                        SessionResults.status.isnot(None),
                        SessionResults.gap_to_leader.isnot(None),
                        SessionResults.total_time.isnot(None),
                    ),
                ).first()
                if has_race_timing is None:
                    SessionResults.query.filter_by(session_id=session.id).delete()
                    db.session.commit()
                    return SessionService.create_session_results(
                        session, year, grand_prix, session_identifier
                    )

            return SessionService._query_ordered_results(session.id)

        return SessionService.create_session_results(
            session, year, grand_prix, session_identifier
        )

    @staticmethod
    def _query_ordered_results(session_id: int):
        return SessionResults.query.filter_by(session_id=session_id).order_by(
            SessionResults.position.is_(None), SessionResults.position
        )

    @staticmethod
    def create_session_results(
        session: Session, year: str, grand_prix: str, session_identifier: str
    ):
        # Use OpenF1 (2023+) and FastF1's Ergast/Jolpica interface instead of
        # session.load(), which hits F1's authenticated live-timing archive.
        created = SessionService._create_results_from_openf1(
            session, year, grand_prix, session_identifier
        )

        if not created:
            SessionService._create_results_from_ergast(
                session, year, grand_prix, session_identifier
            )

        return SessionService._query_ordered_results(session.id)

    @staticmethod
    def _format_ergast_time(value):
        if value is None or pd.isna(value):
            return None
        if isinstance(value, str):
            return value
        return TimeUtils.format_lap_time(value)

    @staticmethod
    def _save_session_result(
        session_id: int,
        driver_id: int,
        position: int | None,
        best_lap: Laps | None = None,
        qualifying_1: str | None = None,
        qualifying_2: str | None = None,
        qualifying_3: str | None = None,
        status: str | None = None,
        gap_to_leader: str | None = None,
        total_time: str | None = None,
    ):
        session_result_model = SessionResults(
            position=position,
            status=status,
            gap_to_leader=gap_to_leader,
            total_time=total_time,
            driver_id=driver_id,
            session_id=session_id,
            best_lap=best_lap,
            qualifying_1=qualifying_1,
            qualifying_2=qualifying_2,
            qualifying_3=qualifying_3,
        )

        try:
            db.session.add(session_result_model)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            print("Session Result Data already exist")

    @staticmethod
    def _find_stint_for_lap(stints: list[dict], driver_number: int, lap_number: int):
        for stint in stints:
            if stint.get("driver_number") != driver_number:
                continue
            lap_start = stint.get("lap_start")
            lap_end = stint.get("lap_end")
            if lap_start is None or lap_end is None:
                continue
            if lap_start <= lap_number <= lap_end:
                return stint
        return None

    @staticmethod
    def _extract_valid_openf1_laps(laps: list[dict]) -> list[dict]:
        completed = [
            lap
            for lap in laps
            if lap.get("lap_duration") is not None
            and lap.get("lap_duration") > 0
            and lap.get("duration_sector_1") is not None
            and lap.get("duration_sector_1") > 0
            and lap.get("duration_sector_2") is not None
            and lap.get("duration_sector_2") > 0
            and lap.get("duration_sector_3") is not None
            and lap.get("duration_sector_3") > 0
        ]
        non_pit_out = [lap for lap in completed if not lap.get("is_pit_out_lap")]
        return non_pit_out if non_pit_out else completed

    @staticmethod
    def _create_results_from_openf1(
        session: Session, year: str, grand_prix: str, session_identifier: str
    ) -> bool:
        if year.isnumeric() and int(year) < 2023:
            return False

        event = session.event or EventService.get_event(year, grand_prix)
        openf1_session = OpenF1Service.find_session(
            year=year,
            session_name=session.session_name,
            session_identifier=session_identifier,
            session_date=session.session_date,
            location=event.location if event else None,
            country=event.country if event else None,
        )
        if not openf1_session:
            return False

        session_key = openf1_session.get("session_key")
        if session_key is None:
            return False

        bundle = OpenF1Service.get_session_bundle(session_key)
        drivers_data = bundle["drivers"]
        if not drivers_data:
            return False

        valid_laps = SessionService._extract_valid_openf1_laps(bundle["laps"])
        stints = bundle["stints"]
        results_by_driver = {
            row["driver_number"]: row
            for row in bundle["results"]
            if row.get("driver_number") is not None
        }

        ergast_df = None
        ergast_by_code = {}
        needs_ergast = (
            not results_by_driver
            or session_identifier.upper() in {"R", "S"}
        ) and session_identifier.upper() in {"R", "Q", "S"}
        if needs_ergast:
            ergast_df = FastF1Service.get_ergast_results(
                year,
                event.round_number if event else grand_prix,
                session_identifier,
                event_name=event.event_name if event else None,
            )
            if ergast_df is not None and not ergast_df.empty:
                for _, erow in ergast_df.iterrows():
                    code = erow.get("driverCode")
                    if pd.notna(code):
                        ergast_by_code[str(code).upper()] = erow
        ergast_leader_seconds = SessionService._get_ergast_leader_seconds(ergast_df)

        min_s1 = min((l["duration_sector_1"] for l in valid_laps), default=None)
        min_s2 = min((l["duration_sector_2"] for l in valid_laps), default=None)
        min_s3 = min((l["duration_sector_3"] for l in valid_laps), default=None)

        best_lap_by_driver_num = {}
        for lap in valid_laps:
            dnum = lap.get("driver_number")
            if dnum is None:
                continue
            current = best_lap_by_driver_num.get(dnum)
            if current is None or lap["lap_duration"] < current["lap_duration"]:
                best_lap_by_driver_num[dnum] = lap

        unique_drivers = {}
        for d in drivers_data:
            dnum = d.get("driver_number")
            if dnum is not None and dnum not in unique_drivers:
                unique_drivers[dnum] = d

        # Determine positions if OpenF1 session_result is unavailable.
        fallback_positions = {}
        if not results_by_driver and not ergast_by_code:
            sorted_dnums = sorted(
                unique_drivers.keys(),
                key=lambda num: (
                    num not in best_lap_by_driver_num,
                    best_lap_by_driver_num[num]["lap_duration"]
                    if num in best_lap_by_driver_num
                    else float("inf"),
                ),
            )
            for idx, dnum in enumerate(sorted_dnums, start=1):
                if dnum in best_lap_by_driver_num:
                    fallback_positions[dnum] = idx

        created_any = False
        best_lap_seconds_by_driver_id = {}
        for dnum, d in unique_drivers.items():
            full_name = d.get("full_name") or d.get("broadcast_name") or str(dnum)
            code = d.get("name_acronym") or str(dnum)
            team = d.get("team_name") or "Unknown"

            driver = DriverService.get_driver(year, full_name, code, team)

            best_lap_model = None
            best_lap = best_lap_by_driver_num.get(dnum)
            if best_lap is not None:
                best_lap_seconds_by_driver_id[driver.id] = best_lap["lap_duration"]
                lap_num = int(best_lap.get("lap_number") or 0)
                stint = SessionService._find_stint_for_lap(stints, dnum, lap_num)
                tyre_compound = stint.get("compound") if stint else None
                tyre_age_start = stint.get("tyre_age_at_start") if stint else None
                lap_start = stint.get("lap_start") if stint else None
                tyre_life = (
                    str(tyre_age_start + max(0, lap_num - lap_start))
                    if tyre_age_start is not None and lap_start is not None
                    else None
                )
                is_fresh_tyre = (
                    (tyre_age_start == 0) if tyre_age_start is not None else None
                )

                best_lap_model = Laps(
                    session_id=session.id,
                    driver_id=driver.id,
                    lap_number=lap_num,
                    lap_time=TimeUtils.format_seconds(best_lap["lap_duration"]),
                    sector_1=TimeUtils.format_seconds(best_lap["duration_sector_1"]),
                    is_sector_1_fastest=(
                        min_s1 is not None and best_lap["duration_sector_1"] == min_s1
                    ),
                    sector_2=TimeUtils.format_seconds(best_lap["duration_sector_2"]),
                    is_sector_2_fastest=(
                        min_s2 is not None and best_lap["duration_sector_2"] == min_s2
                    ),
                    sector_3=TimeUtils.format_seconds(best_lap["duration_sector_3"]),
                    is_sector_3_fastest=(
                        min_s3 is not None and best_lap["duration_sector_3"] == min_s3
                    ),
                    tyre_compound=tyre_compound,
                    tyre_life=tyre_life,
                    is_fresh_tyre=is_fresh_tyre,
                )

            q1 = q2 = q3 = None
            position = None
            status = None
            gap_to_leader = None
            total_time = None
            res_row = results_by_driver.get(dnum)
            erow = ergast_by_code.get(code.upper())

            if res_row is not None:
                raw_pos = res_row.get("position")
                position = int(raw_pos) if raw_pos is not None else None
                duration = res_row.get("duration")
                if isinstance(duration, list):
                    q1 = TimeUtils.format_seconds(duration[0]) if len(duration) > 0 else None
                    q2 = TimeUtils.format_seconds(duration[1]) if len(duration) > 1 else None
                    q3 = TimeUtils.format_seconds(duration[2]) if len(duration) > 2 else None
                elif isinstance(duration, (int, float)):
                    total_time = TimeUtils.format_duration(duration)

                raw_gap = res_row.get("gap_to_leader")
                if isinstance(raw_gap, (int, float)):
                    gap_to_leader = (
                        "Leader" if position == 1 or raw_gap == 0 else TimeUtils.format_gap(raw_gap)
                    )
                elif isinstance(raw_gap, str) and raw_gap.strip():
                    gap_to_leader = raw_gap.strip()

                if res_row.get("dsq"):
                    status = "DSQ"
                elif res_row.get("dns"):
                    status = "DNS"
                elif res_row.get("dnf"):
                    status = "DNF"
                elif isinstance(raw_gap, str) and raw_gap.strip():
                    status = raw_gap.strip()
                elif position is not None:
                    status = "Finished"

                if erow is not None and session_identifier.upper() in {"R", "S"}:
                    e_status, e_gap, e_total = SessionService._extract_ergast_race_fields(
                        erow, ergast_leader_seconds
                    )
                    if e_status and (status in {None, "DNF", "Finished"}):
                        status = e_status
                    gap_to_leader = gap_to_leader or e_gap
                    total_time = total_time or e_total
            elif erow is not None:
                raw_pos = erow.get("position")
                position = int(raw_pos) if pd.notna(raw_pos) else None
                q1 = SessionService._format_ergast_time(erow.get("Q1"))
                q2 = SessionService._format_ergast_time(erow.get("Q2"))
                q3 = SessionService._format_ergast_time(erow.get("Q3"))
                if session_identifier.upper() in {"R", "S"}:
                    status, gap_to_leader, total_time = (
                        SessionService._extract_ergast_race_fields(
                            erow, ergast_leader_seconds
                        )
                    )
            else:
                position = fallback_positions.get(dnum)

            SessionService._save_session_result(
                session_id=session.id,
                driver_id=driver.id,
                position=position,
                best_lap=best_lap_model,
                qualifying_1=q1,
                qualifying_2=q2,
                qualifying_3=q3,
                status=status,
                gap_to_leader=gap_to_leader,
                total_time=total_time,
            )
            created_any = True

        if session_identifier.upper() in ["FP1", "FP2", "FP3"]:
            SessionService._rank_practice_results(
                session.id, best_lap_seconds_by_driver_id
            )

        return created_any

    @staticmethod
    def _rank_practice_results(
        session_id: int,
        driver_best_seconds: dict[int, float],
    ):
        results = SessionResults.query.filter_by(session_id=session_id).all()
        ranked = sorted(
            results,
            key=lambda r: (
                r.driver_id not in driver_best_seconds,
                driver_best_seconds.get(r.driver_id, float("inf")),
            ),
        )
        p1_seconds = None
        for index, result in enumerate(ranked, start=1):
            if result.driver_id in driver_best_seconds:
                secs = driver_best_seconds[result.driver_id]
                if p1_seconds is None:
                    p1_seconds = secs
                result.position = index
                result.gap_to_leader = (
                    "Leader" if index == 1 else TimeUtils.format_gap(secs - p1_seconds)
                )
        db.session.commit()

    @staticmethod
    def _to_seconds(value) -> float | None:
        if value is None or pd.isna(value):
            return None
        if hasattr(value, "total_seconds"):
            return float(value.total_seconds())
        if isinstance(value, (int, float)):
            return float(value)
        return None

    @staticmethod
    def _get_ergast_leader_seconds(results_df) -> float | None:
        if results_df is None or results_df.empty:
            return None
        for _, row in results_df.iterrows():
            pos = row.get("position")
            if pd.notna(pos) and int(pos) == 1:
                millis = row.get("totalRaceMillis")
                if millis is not None and pd.notna(millis):
                    return float(millis) / 1000.0
                return SessionService._to_seconds(row.get("totalRaceTime"))
        return None

    @staticmethod
    def _extract_ergast_race_fields(row, leader_seconds: float | None):
        raw_status = row.get("status")
        status = str(raw_status) if raw_status is not None and pd.notna(raw_status) else None

        raw_pos = row.get("position")
        position = int(raw_pos) if raw_pos is not None and pd.notna(raw_pos) else None

        total_time = None
        gap_to_leader = None

        millis = row.get("totalRaceMillis")
        if millis is not None and pd.notna(millis):
            total_secs = float(millis) / 1000.0
            total_time = TimeUtils.format_duration(total_secs)
            if position == 1:
                gap_to_leader = "Leader"
            elif leader_seconds is not None:
                gap_to_leader = TimeUtils.format_gap(total_secs - leader_seconds)
        else:
            race_secs = SessionService._to_seconds(row.get("totalRaceTime"))
            if race_secs is not None:
                if position == 1:
                    total_time = TimeUtils.format_duration(race_secs)
                    gap_to_leader = "Leader"
                elif leader_seconds is not None:
                    if race_secs > leader_seconds * 0.5:
                        total_time = TimeUtils.format_duration(race_secs)
                        gap_to_leader = TimeUtils.format_gap(race_secs - leader_seconds)
                    else:
                        gap_to_leader = TimeUtils.format_gap(race_secs)
                        total_time = TimeUtils.format_duration(leader_seconds + race_secs)

        if gap_to_leader is None and status and status != "Finished":
            gap_to_leader = status

        return status, gap_to_leader, total_time

    @staticmethod
    def _create_results_from_ergast(
        session: Session, year: str, grand_prix: str, session_identifier: str
    ) -> bool:
        event = session.event or EventService.get_event(year, grand_prix)
        results_df = FastF1Service.get_ergast_results(
            year,
            event.round_number if event else grand_prix,
            session_identifier,
            event_name=event.event_name if event else None,
        )
        if results_df is None or results_df.empty:
            return False

        is_race_like = session_identifier.upper() in {"R", "S"}
        leader_seconds = (
            SessionService._get_ergast_leader_seconds(results_df)
            if is_race_like
            else None
        )

        for _, row in results_df.iterrows():
            given = row.get("givenName")
            family = row.get("familyName")
            full_name = " ".join(
                str(part) for part in (given, family) if pd.notna(part)
            ).strip()
            if not full_name:
                continue

            raw_code = row.get("driverCode")
            code = (
                str(raw_code)
                if pd.notna(raw_code)
                else str(family or full_name)[:3].upper()
            )
            raw_team = row.get("constructorName")
            team = str(raw_team) if pd.notna(raw_team) else "Unknown"

            driver = DriverService.get_driver(year, full_name, code, team)

            raw_pos = row.get("position")
            position = int(raw_pos) if pd.notna(raw_pos) else None

            best_lap_model = None
            fastest_lap_time = SessionService._format_ergast_time(
                row.get("fastestLapTime")
            )
            if fastest_lap_time is not None:
                raw_lap_num = row.get("fastestLap")
                lap_num = int(raw_lap_num) if pd.notna(raw_lap_num) else 0
                best_lap_model = Laps(
                    session_id=session.id,
                    driver_id=driver.id,
                    lap_number=lap_num,
                    lap_time=fastest_lap_time,
                )

            status = gap_to_leader = total_time = None
            if is_race_like:
                status, gap_to_leader, total_time = (
                    SessionService._extract_ergast_race_fields(row, leader_seconds)
                )

            SessionService._save_session_result(
                session_id=session.id,
                driver_id=driver.id,
                position=position,
                best_lap=best_lap_model,
                qualifying_1=SessionService._format_ergast_time(row.get("Q1")),
                qualifying_2=SessionService._format_ergast_time(row.get("Q2")),
                qualifying_3=SessionService._format_ergast_time(row.get("Q3")),
                status=status,
                gap_to_leader=gap_to_leader,
                total_time=total_time,
            )

        return True

    @staticmethod
    def create_session(year: str, grand_prix: str, session_identifier: str):
        event: Event | None = EventService.get_event(year, grand_prix)
        if event is not None:
            result = Session.query.filter_by(
                year=year, event_id=event.id, session_identifier=session_identifier
            ).first()
            if result is not None:
                return result

        result = Session.query.filter_by(
            year=year, grand_prix=grand_prix, session_identifier=session_identifier
        ).first()

        if result is not None:
            return result

        event_lookup = event.event_name if event is not None else grand_prix
        session = FastF1Service.get_session(year, event_lookup, session_identifier)

        session_model = Session(
            year=year,
            grand_prix=event.slug if event is not None else grand_prix,
            session_identifier=session_identifier,
            session_name=session.name,
            session_date=DateUtils.convert_date_to_string(session.date),
            event_id=event.id if event is not None else None,
            circuit_photo_url=PathUtils.get_circuit_image_url(
                event.event_name if event is not None else grand_prix
            ),
        )
        db.session.add(session_model)
        db.session.commit()

        return session_model
