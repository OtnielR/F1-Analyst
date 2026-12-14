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
    round_number = request.json.get("round_number")

    if year is None:
        return {"Error": "year is required"}, 200
    if round_number is None:
        return {"Error": "round number is required"}, 200

    year = str(year)
    round_number = str(round_number)

    event = EventService.get_event(year, round_number)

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
