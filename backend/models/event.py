from slugify import slugify

from config.db import db


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.String(100), nullable=False)
    round_number = db.Column(db.String, nullable=False)
    country = db.Column(db.String(100))
    country_code = db.Column(db.String(100))
    location = db.Column(db.String(150))
    official_event_name = db.Column(db.String(250))
    event_date = db.Column(db.String(50))
    event_name = db.Column(db.String(150))
    event_format = db.Column(db.String(50))
    session_1 = db.Column(db.String(50))
    session_1_abbreviation = db.Column(db.String(10))
    session_1_date = db.Column(db.String(50))
    session_1_date_utc = db.Column(db.String(50))
    session_2 = db.Column(db.String(50))
    session_2_abbreviation = db.Column(db.String(10))
    session_2_date = db.Column(db.String(50))
    session_2_date_utc = db.Column(db.String(50))
    session_3 = db.Column(db.String(50))
    session_3_abbreviation = db.Column(db.String(10))
    session_3_date = db.Column(db.String(50))
    session_3_date_utc = db.Column(db.String(50))
    session_4 = db.Column(db.String(50))
    session_4_abbreviation = db.Column(db.String(10))
    session_4_date = db.Column(db.String(50))
    session_4_date_utc = db.Column(db.String(50))
    session_5 = db.Column(db.String(50))
    session_5_abbreviation = db.Column(db.String(10))
    session_5_date = db.Column(db.String(50))
    session_5_date_utc = db.Column(db.String(50))
    f1_api_support = db.Column(db.Boolean, default=True)
    circuit_photo_url = db.Column(db.String, nullable=False)

    __table_args__ = (db.UniqueConstraint("year", "round_number", name="uq_event"),)

    @property
    def slug(self) -> str:
        return slugify(self.event_name or self.official_event_name or str(self.round_number))

    def to_dict(self):
        return {
            "id": self.id,
            "year": self.year,
            "round_number": self.round_number,
            "slug": self.slug,
        }
