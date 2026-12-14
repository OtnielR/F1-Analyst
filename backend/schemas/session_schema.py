from marshmallow import Schema, fields, validate

from schemas.event_schema import EventSchema


class SessionSchema(Schema):
    id = fields.Int(dump_only=True)
    year = fields.Int(required=True, validate=validate.Range(min=1900, max=2100))
    grand_prix = fields.String(required=True)
    session_identifier = fields.String(required=True)
    session_name = fields.String()
    session_date = fields.String()
    circuit_photo_url = fields.String()

    event_id = fields.Int()
    event = fields.Nested(EventSchema)
