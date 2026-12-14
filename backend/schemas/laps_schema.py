from marshmallow import Schema, fields


class LapsSchema(Schema):
    id = fields.Int()
    lap_number = fields.Int()
    lap_time = fields.String()
    sector_1 = fields.String()
    is_sector_1_fastest = fields.Boolean()
    sector_2 = fields.String()
    is_sector_2_fastest = fields.Boolean()
    sector_3 = fields.String()
    is_sector_3_fastest = fields.Boolean()
    is_pit_lap = fields.Boolean()
    tyre_compound = fields.String()
    tyre_life = fields.String()
    is_fresh_tyre = fields.Boolean()

    session_id = fields.Int()
