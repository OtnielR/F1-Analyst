from sqlalchemy.exc import IntegrityError

from config.db import db
from models.season import Season
from service.fastf1_service import FastF1Service
from utils.fastf1_utils import FastF1Utils


class SeasonService:
    @staticmethod
    def get_all():
        return Season.query.all()

    @staticmethod
    def get_by_year(year: str):
        season = Season.query.filter_by(year=year).first()

        if season is not None:
            return season

        season = SeasonService.create(year)

        return season

    @staticmethod
    def create(year: str):
        event_schedule = FastF1Service.get_event_schedule(year)
        total_event = FastF1Utils.get_total_event(event_schedule)

        try:
            season = Season(year=year, total_event=total_event)
            db.session.add(season)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            print("Season already exist")

        return season
