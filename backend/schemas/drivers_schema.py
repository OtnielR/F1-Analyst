from marshmallow import Schema, fields, validate


class DriversSchema(Schema):
    id = fields.Int(dump_only=True)
    year = fields.Int(required=True, validate=validate.Range(min=1900, max=2100))
    full_name = fields.String()
    code = fields.String()
    team = fields.String()
