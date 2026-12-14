import json
import math
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from slugify import slugify

from service.event_service import EventService


class TrackService:
    BACKEND_DIR = Path(__file__).resolve().parent.parent
    TRACKS_FILE = BACKEND_DIR / "data" / "tracks.json"
    LAYOUTS_CACHE_FILE = BACKEND_DIR / "data" / "track_layouts.json"
    STATIC_LAYOUT_DIR = BACKEND_DIR / "static" / "track-layout"

    CIRCUITS_GEOJSON_URL = (
        "https://raw.githubusercontent.com/bacinger/f1-circuits/master/f1-circuits.geojson"
    )
    LOCATIONS_JSON_URL = (
        "https://raw.githubusercontent.com/bacinger/f1-circuits/master/f1-locations.json"
    )

    @classmethod
    def _load_tracks(cls) -> list[dict]:
        if not cls.TRACKS_FILE.exists():
            return []
        with cls.TRACKS_FILE.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
            return data if isinstance(data, list) else []

    @classmethod
    def get_all_tracks(cls) -> list[dict]:
        return cls._load_tracks()

    @classmethod
    def _find_static_layout_url(cls, track: dict, slug: str | None) -> str | None:
        if not cls.STATIC_LAYOUT_DIR.exists():
            return None
        candidates = []
        if slug:
            candidates.append(slug)
        candidates.append(track.get("id", ""))
        candidates.extend(track.get("slugs", []))
        for candidate in candidates:
            if not candidate:
                continue
            for ext in ("svg", "png", "jpg", "jpeg", "webp"):
                file_path = cls.STATIC_LAYOUT_DIR / f"{candidate}.{ext}"
                if file_path.exists():
                    return f"/static/track-layout/{candidate}.{ext}"
        return None

    @classmethod
    def _load_layouts_cache(cls) -> dict:
        if not cls.LAYOUTS_CACHE_FILE.exists():
            return {}
        try:
            with cls.LAYOUTS_CACHE_FILE.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
                return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}

    @classmethod
    def _save_layouts_cache(cls, cache: dict) -> None:
        cls.LAYOUTS_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with cls.LAYOUTS_CACHE_FILE.open("w", encoding="utf-8") as fh:
            json.dump(cache, fh, indent=2)

    @staticmethod
    def _fetch_json(url: str):
        request = Request(
            url,
            headers={"User-Agent": "F1-Analyst/1.0", "Accept": "application/json"},
        )
        try:
            with urlopen(request, timeout=6) as response:
                return json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, ValueError):
            return None

    @staticmethod
    def _coords_to_svg_path(coords: list[list[float]]) -> str | None:
        if not coords or len(coords) < 3:
            return None

        avg_lat = sum(c[1] for c in coords) / len(coords)
        cos_lat = math.cos(math.radians(avg_lat)) or 1.0

        projected = [(c[0] * cos_lat, -c[1]) for c in coords]
        xs = [p[0] for p in projected]
        ys = [p[1] for p in projected]

        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        span_x = max_x - min_x
        span_y = max_y - min_y
        span = max(span_x, span_y)
        if span <= 0:
            return None

        padding = 8.0
        usable = 100.0 - 2 * padding
        scale = usable / span
        offset_x = padding + (usable - span_x * scale) / 2.0
        offset_y = padding + (usable - span_y * scale) / 2.0

        step = max(1, len(projected) // 180)
        sampled = projected[::step]
        if sampled[-1] != projected[-1]:
            sampled.append(projected[-1])

        points = [
            f"{offset_x + (x - min_x) * scale:.2f},{offset_y + (y - min_y) * scale:.2f}"
            for x, y in sampled
        ]
        return "M " + " L ".join(points) + " Z"

    @classmethod
    def _build_layout_cache_from_geojson(cls) -> dict:
        geojson = cls._fetch_json(cls.CIRCUITS_GEOJSON_URL)
        locations = cls._fetch_json(cls.LOCATIONS_JSON_URL)
        if not isinstance(geojson, dict) or "features" not in geojson:
            return {}

        loc_by_id = {}
        if isinstance(locations, list):
            for loc in locations:
                loc_id = loc.get("id")
                if loc_id:
                    loc_by_id[loc_id] = loc

        cache = {}
        for feature in geojson.get("features", []):
            props = feature.get("properties") or {}
            geom = feature.get("geometry") or {}
            if geom.get("type") != "LineString":
                continue

            svg_path = cls._coords_to_svg_path(geom.get("coordinates") or [])
            if not svg_path:
                continue

            feat_id = props.get("id")
            loc_meta = loc_by_id.get(feat_id, {})
            keys = {
                slugify(str(val))
                for val in (
                    props.get("Location"),
                    props.get("Name"),
                    loc_meta.get("location"),
                    loc_meta.get("name"),
                )
                if val
            }
            for key in keys:
                cache[key] = svg_path

        if cache:
            cls._save_layouts_cache(cache)
        return cache

    @classmethod
    def _get_svg_path(cls, track: dict) -> str | None:
        cache = cls._load_layouts_cache()
        keys = [
            slugify(str(val))
            for val in (track.get("location"), track.get("full_track_name"), track.get("id"))
            if val
        ]
        for key in keys:
            if key in cache:
                return cache[key]

        # Fetch once if cache file doesn't exist yet.
        if not cls.LAYOUTS_CACHE_FILE.exists():
            cache = cls._build_layout_cache_from_geojson()
            for key in keys:
                if key in cache:
                    return cache[key]

        return None

    @classmethod
    def get_track_info(
        cls,
        slug: str | None = None,
        year: str | None = None,
        location: str | None = None,
    ) -> dict | None:
        tracks = cls._load_tracks()
        if not tracks:
            return None

        resolved_location = (location or "").strip()
        resolved_slug = slugify(slug) if slug else ""

        if year and slug and not resolved_location:
            event = EventService.get_event(str(year), str(slug))
            if event is not None:
                resolved_location = event.location or ""
                resolved_slug = event.slug

        matched = None
        if resolved_location:
            loc_slug = slugify(resolved_location)
            for track in tracks:
                track_loc = slugify(track.get("location", ""))
                if track_loc and (track_loc == loc_slug or loc_slug in track_loc or track_loc in loc_slug):
                    matched = track
                    break

        if matched is None and resolved_slug:
            candidates = [
                track
                for track in tracks
                if resolved_slug in [slugify(s) for s in track.get("slugs", [])]
            ]
            if len(candidates) == 1:
                matched = candidates[0]
            elif len(candidates) > 1:
                # Disambiguate shared slugs (e.g., Spanish GP in Madrid 2026+ vs Barcelona <=2025).
                if year and str(year).isdigit() and int(str(year)) >= 2026 and resolved_slug == "spanish-grand-prix":
                    matched = next((c for c in candidates if c.get("id") == "madrid"), candidates[0])
                else:
                    matched = candidates[0]

        if matched is None:
            return None

        result = dict(matched)
        result["layout_image_url"] = cls._find_static_layout_url(matched, resolved_slug)
        result["layout_svg_path"] = cls._get_svg_path(matched)
        return result
