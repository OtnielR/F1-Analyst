from config.db import db


class Laps(db.Model):
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    lap_number = db.Column(db.Integer, nullable=False)
    lap_time = db.Column(db.String(50))
    sector_1 = db.Column(db.String(50))
    is_sector_1_fastest = db.Column(db.Boolean)
    sector_2 = db.Column(db.String(50))
    is_sector_2_fastest = db.Column(db.Boolean)
    sector_3 = db.Column(db.String(50))
    is_sector_3_fastest = db.Column(db.Boolean)
    is_pit_lap = db.Column(db.Boolean)
    tyre_compound = db.Column(db.String(50))
    tyre_life = db.Column(db.String(10))
    is_fresh_tyre = db.Column(db.Boolean)

    # Foreign Key

    session_id = db.Column(db.Integer, db.ForeignKey("session.id"))
    driver_id = db.Column(db.Integer, db.ForeignKey("drivers.id"))
