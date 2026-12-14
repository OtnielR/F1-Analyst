from slugify import slugify
from sqlalchemy.exc import IntegrityError

from config.db import db
from models.event import Event
from models.season import Season
from service.fastf1_service import FastF1Service
from service.season_service import SeasonService
from utils.country_utils import CountryUtils
from utils.date_utils import DateUtils
from utils.fastf1_utils import FastF1Utils
from utils.path_utils import PathUtils


class EventService:
    @staticmethod
    def get_events():
        return Event.query.all()

    @staticmethod
    def _find_event_by_slug(year: str, target_slug: str):
        events = Event.query.filter_by(year=year).all()
        for ev in events:
            if ev.slug == target_slug:
                return ev
            if ev.official_event_name and slugify(ev.official_event_name) == target_slug:
                return ev
        return None

    @staticmethod
    def get_event(year: str, round_number: str):
        identifier = str(round_number).strip()
        if identifier.isdigit():
            event = Event.query.filter_by(year=year, round_number=identifier).first()
            if event is not None:
                return event
            return EventService.create_event(year, identifier)

        target_slug = slugify(identifier)
        event = EventService._find_event_by_slug(year, target_slug)
        if event is not None:
            return event

        EventService.get_event_schedule(year)
        return EventService._find_event_by_slug(year, target_slug)

    @staticmethod
    def get_event_schedule(year: str):
        season = Season.query.filter_by(year=year).first()

        if season is None:
            season = SeasonService.create(year)

        for round in range(1, season.total_event + 1):
            event = EventService.get_event(year, str(round))

        return Event.query.filter_by(year=year).order_by(
            db.cast(Event.round_number, db.Integer)
        )

    @staticmethod
    def create_event(year: str, round_number: str):
        event = FastF1Service.get_event(year, round_number)

        event_model = Event(
            year=year,
            round_number=round_number,
            country=event["Country"],
            country_code=CountryUtils.convert_country_name_to_iso(event["Country"]),
            location=event["Location"],
            official_event_name=event["OfficialEventName"],
            event_date=DateUtils.convert_date_to_string(event["EventDate"]),
            event_name=event["EventName"],
            event_format=event["EventFormat"],
            session_1=event["Session1"],
            session_1_abbreviation=FastF1Utils.convert_session_name_into_abbreviation(
                event["Session1"]
            ),
            session_1_date=DateUtils.convert_date_to_string(event["Session1Date"]),
            session_1_date_utc=DateUtils.convert_date_to_string(
                event["Session1DateUtc"]
            ),
            session_2=event["Session2"],
            session_2_abbreviation=FastF1Utils.convert_session_name_into_abbreviation(
                event["Session2"]
            ),
            session_2_date=DateUtils.convert_date_to_string(event["Session2Date"]),
            session_2_date_utc=DateUtils.convert_date_to_string(
                event["Session2DateUtc"]
            ),
            session_3=event["Session3"],
            session_3_abbreviation=FastF1Utils.convert_session_name_into_abbreviation(
                event["Session3"]
            ),
            session_3_date=DateUtils.convert_date_to_string(event["Session3Date"]),
            session_3_date_utc=DateUtils.convert_date_to_string(
                event["Session3DateUtc"]
            ),
            session_4=event["Session4"],
            session_4_abbreviation=FastF1Utils.convert_session_name_into_abbreviation(
                event["Session4"]
            ),
            session_4_date=DateUtils.convert_date_to_string(event["Session4Date"]),
            session_4_date_utc=DateUtils.convert_date_to_string(
                event["Session4DateUtc"]
            ),
            session_5=event["Session5"],
            session_5_abbreviation=FastF1Utils.convert_session_name_into_abbreviation(
                event["Session5"]
            ),
            session_5_date=DateUtils.convert_date_to_string(event["Session5Date"]),
            session_5_date_utc=DateUtils.convert_date_to_string(
                event["Session5DateUtc"]
            ),
            f1_api_support=event["F1ApiSupport"],
            circuit_photo_url=PathUtils.get_circuit_image_url(event["EventName"]),
        )

        try:
            db.session.add(event_model)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            print("Event data already exist")

        return event_model
