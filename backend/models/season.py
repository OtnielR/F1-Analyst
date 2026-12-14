from config.db import db


class Season(db.Model):
    year = db.Column(db.String(100), primary_key=True, nullable=False)
    total_event = db.Column(db.Integer)

    def to_dict(self):
        return {"id": self.id, "year": self.year}
