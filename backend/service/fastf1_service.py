import fastf1
from fastf1.ergast import Ergast
from slugify import slugify


class FastF1Service:
    @staticmethod
    def get_session(year: str, grand_prix: str, session_identifier: str):
        if year.isnumeric():
            year = int(year)
        if grand_prix.isnumeric():
            grand_prix = int(grand_prix)

        session = fastf1.get_session(year, grand_prix, session_identifier)

        return session

    @staticmethod
    def get_loaded_session(
        year: str,
        grand_prix: str,
        session_identifier,
        laps: bool = False,
        telemetry: bool = False,
        weather: bool = False,
        messages: bool = False,
    ):
        if year.isnumeric():
            year = int(year)
        if grand_prix.isnumeric():
            grand_prix = int(grand_prix)

        session = fastf1.get_session(year, grand_prix, session_identifier)

        session.load(
            laps=laps,
            telemetry=telemetry,
            weather=weather,
            messages=messages,
        )

        return session

    @staticmethod
    def _resolve_ergast_round(season, round_number: str, event_name: str | None):
        if event_name:
            target_slug = slugify(event_name)
            try:
                ergast_schedule = fastf1.get_event_schedule(season, force_ergast=True)
                for _, ev in ergast_schedule.iterrows():
                    ev_name = ev.get("EventName")
                    if ev_name and slugify(str(ev_name)) == target_slug:
                        return int(ev["RoundNumber"])
                # Event is not present in Ergast (e.g. a canceled race).
                return None
            except Exception as err:
                print(f"Failed to resolve Ergast round for {event_name}: {err}")

        return int(round_number) if str(round_number).isnumeric() else round_number

    @staticmethod
    def get_ergast_results(
        year: str,
        round_number: str,
        session_identifier: str,
        event_name: str | None = None,
    ):
        ergast = Ergast()
        season = int(year) if year.isnumeric() else year
        round_id = FastF1Service._resolve_ergast_round(
            season, round_number, event_name
        )
        if round_id is None:
            return None

        identifier = session_identifier.upper()

        if identifier == "R":
            response = ergast.get_race_results(season=season, round=round_id)
        elif identifier == "Q":
            response = ergast.get_qualifying_results(season=season, round=round_id)
        elif identifier == "S":
            response = ergast.get_sprint_results(season=season, round=round_id)
        else:
            return None

        if not response.content:
            return None

        return response.content[0]

    @staticmethod
    def get_event(year: str, round_identifier: str):
        print(f"Year: {year}, Round: {round_identifier}")

        if year.isnumeric():
            year = int(year)
        if round_identifier.isnumeric():
            round_identifier = int(round_identifier)

        event = fastf1.get_event(year, round_identifier)

        return event

    @staticmethod
    def get_event_schedule(year: str):
        year = int(year)
        event_schedule = fastf1.get_event_schedule(year)

        return event_schedule
