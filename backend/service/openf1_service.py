import json
from datetime import datetime
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class OpenF1Service:
    BASE_URL = "https://api.openf1.org/v1"
    TIMEOUT_SECONDS = 15

    SESSION_NAME_ALIASES = {
        "practice 1": {"practice 1", "fp1"},
        "practice 2": {"practice 2", "fp2"},
        "practice 3": {"practice 3", "fp3"},
        "qualifying": {"qualifying", "q"},
        "sprint qualifying": {"sprint qualifying", "sprint shootout", "sq"},
        "sprint shootout": {"sprint shootout", "sprint qualifying", "sq"},
        "sprint": {"sprint", "s"},
        "race": {"race", "r"},
    }

    @classmethod
    def _get_json(cls, endpoint: str, params: dict) -> list[dict]:
        query = urlencode(params)
        url = f"{cls.BASE_URL}/{endpoint}?{query}"
        request = Request(
            url,
            headers={
                "User-Agent": "F1-Analyst/1.0",
                "Accept": "application/json",
            },
        )
        try:
            with urlopen(request, timeout=cls.TIMEOUT_SECONDS) as response:
                data = json.loads(response.read().decode("utf-8"))
                return data if isinstance(data, list) else []
        except (HTTPError, URLError, TimeoutError, ValueError) as err:
            print(f"OpenF1 request failed for {url}: {err}")
            return []

    @classmethod
    def _normalize_session_names(
        cls, session_name: str, session_identifier: str
    ) -> set[str]:
        candidates = set()
        for raw in (session_name, session_identifier):
            key = (raw or "").strip().lower()
            if not key:
                continue
            candidates.add(key)
            candidates.update(cls.SESSION_NAME_ALIASES.get(key, set()))
        return candidates

    @staticmethod
    def _parse_datetime(value: str | None) -> datetime | None:
        if not value:
            return None
        cleaned = value.strip().replace("Z", "+00:00")
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                return datetime.strptime(cleaned[:19], fmt)
            except ValueError:
                continue
        try:
            parsed = datetime.fromisoformat(cleaned)
            return parsed.replace(tzinfo=None)
        except ValueError:
            return None

    @classmethod
    def find_session(
        cls,
        year: str,
        session_name: str,
        session_identifier: str,
        session_date: str | None = None,
        location: str | None = None,
        country: str | None = None,
    ) -> dict | None:
        sessions = cls._get_json("sessions", {"year": year})
        if not sessions:
            return None

        accepted_names = cls._normalize_session_names(session_name, session_identifier)
        matching_name_sessions = [
            s
            for s in sessions
            if (s.get("session_name") or "").strip().lower() in accepted_names
        ]
        if not matching_name_sessions:
            return None

        target_dt = cls._parse_datetime(session_date)
        if target_dt is not None:
            scored = []
            for s in matching_name_sessions:
                start_dt = cls._parse_datetime(s.get("date_start"))
                if start_dt is None:
                    continue
                diff_seconds = abs((start_dt - target_dt).total_seconds())
                if diff_seconds <= 2 * 86400:
                    scored.append((diff_seconds, s))
            if scored:
                scored.sort(key=lambda item: item[0])
                return scored[0][1]

        location_lower = (location or "").strip().lower()
        country_lower = (country or "").strip().lower()
        for s in matching_name_sessions:
            s_loc = (s.get("location") or "").strip().lower()
            s_circuit = (s.get("circuit_short_name") or "").strip().lower()
            s_country = (s.get("country_name") or "").strip().lower()
            if location_lower and (
                location_lower in s_loc
                or s_loc in location_lower
                or location_lower in s_circuit
            ):
                return s
            if country_lower and (country_lower in s_country or s_country in country_lower):
                return s

        return None

    @classmethod
    def get_session_bundle(cls, session_key: int) -> dict:
        drivers = cls._get_json("drivers", {"session_key": session_key})
        laps = cls._get_json("laps", {"session_key": session_key})
        stints = cls._get_json("stints", {"session_key": session_key})
        results = cls._get_json("session_result", {"session_key": session_key})
        return {
            "drivers": drivers,
            "laps": laps,
            "stints": stints,
            "results": results,
        }
