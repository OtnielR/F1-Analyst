from config.db import db


class Session(db.Model):
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    year = db.Column(db.String(100), nullable=False)
    grand_prix = db.Column(db.String(200), nullable=False)
    session_identifier = db.Column(db.String, nullable=False)
    session_name = db.Column(db.String(100), nullable=False)
    session_date = db.Column(db.String(50))
    circuit_photo_url = db.Column(db.String, nullable=False)

    # Foreign Key

    event_id = db.Column(db.Integer, db.ForeignKey("event.id"))

    # Relationship

    event = db.Relationship("Event")

    def to_dict(self):
        return {"id": self.id, "grand_prix": self.grand_prix}
