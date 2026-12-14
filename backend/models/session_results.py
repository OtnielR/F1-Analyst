from config.db import db


class SessionResults(db.Model):
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    position = db.Column(db.Integer, nullable=True)
    status = db.Column(db.Integer, nullable=True)
    gap_to_leader = db.Column(db.String(50))
    total_time = db.Column(db.String(50))
    qualifying_1 = db.Column(db.String(50))
    qualifying_2 = db.Column(db.String(50))
    qualifying_3 = db.Column(db.String(50))

    # Foreign Key

    session_id = db.Column(db.Integer, db.ForeignKey("session.id"))
    driver_id = db.Column(db.Integer, db.ForeignKey("drivers.id"))
    best_lap_id = db.Column(db.Integer, db.ForeignKey("laps.id"))

    # Relationship

    driver = db.Relationship("Drivers", backref="session_results")
    best_lap = db.Relationship("Laps")

    __table_args__ = (
        db.UniqueConstraint("session_id", "driver_id", name="uq_session_driver"),
    )
