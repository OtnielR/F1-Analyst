from flask import Blueprint, request

from schemas.event_schema import EventSchema
from service.event_service import EventService

event_bp = Blueprint("event", __name__, url_prefix="/event")
event_schema = EventSchema()
event_list_schema = EventSchema(many=True)


@event_bp.route("/", methods=["GET"])
def get_events():
    events = EventService.get_events()

    return event_list_schema.dump(events)


@event_bp.route("/details", methods=["POST"])
def get_event():
    year = request.json.get("year")
    identifier = request.json.get("slug") or request.json.get("round_number")

    if year is None:
        return {"Error": "year is required"}, 200
    if identifier is None:
        return {"Error": "slug or round_number is required"}, 200

    year = str(year)
    identifier = str(identifier)

    event = EventService.get_event(year, identifier)
    if event is None:
        return {"Error": "event not found"}, 404

    return event_schema.dump(event)


@event_bp.route("/schedule", methods=["POST"])
def get_event_schedule():
    year = request.json.get("year")

    if year is None:
        return {"Error": "year is required"}, 200

    year = str(year)
    print(f"Event Schedule: {year}")

    event_schedule = EventService.get_event_schedule(year)

    return event_list_schema.dump(event_schedule)
