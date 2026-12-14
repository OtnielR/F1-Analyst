from config.db import db


class Drivers(db.Model):
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    code = db.Column(db.String(5), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    team = db.Column(db.String(50))
