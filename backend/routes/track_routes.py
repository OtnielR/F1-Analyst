from flask import Blueprint, jsonify, request

from service.track_service import TrackService

track_bp = Blueprint("track", __name__, url_prefix="/track")


@track_bp.route("/", methods=["GET"])
def get_tracks():
    return jsonify(TrackService.get_all_tracks())


@track_bp.route("/details", methods=["POST"])
def get_track_details():
    payload = request.get_json(silent=True) or {}
    slug = payload.get("slug") or payload.get("round_number")
    year = payload.get("year")
    location = payload.get("location")

    if not slug and not location:
        return {"Error": "slug or location is required"}, 400

    track = TrackService.get_track_info(
        slug=str(slug) if slug is not None else None,
        year=str(year) if year is not None else None,
        location=str(location) if location is not None else None,
    )

    if track is None:
        return {"Error": "track not found"}, 404

    return jsonify(track)
