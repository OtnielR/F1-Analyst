from marshmallow import Schema, fields, validate


class SeasonSchema(Schema):
    id = fields.Int(dump_only=True)
    year = fields.Int(required=True, validate=validate.Range(min=1900, max=2100))
    total_event = fields.Int()
