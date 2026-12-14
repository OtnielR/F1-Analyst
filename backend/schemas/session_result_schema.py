from marshmallow import Schema, fields

from schemas.drivers_schema import DriversSchema
from schemas.laps_schema import LapsSchema


class SessionResultSchema(Schema):
    id = fields.Int()
    position = fields.Int()
    driver_id = fields.Int()
    session_id = fields.Int()
    qualifying_1 = fields.String()
    qualifying_2 = fields.String()
    qualifying_3 = fields.String()
    driver = fields.Nested(DriversSchema)
    best_lap = fields.Nested(LapsSchema)
