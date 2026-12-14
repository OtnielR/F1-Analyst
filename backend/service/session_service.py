from sqlalchemy.exc import IntegrityError

from config.db import db
from models.event import Event
from models.session import Session
from models.session_results import SessionResults
from service.driver_service import DriverService
from service.event_service import EventService
from service.fastf1_service import FastF1Service
from service.laps_service import LapsService
from utils.date_utils import DateUtils
from utils.path_utils import PathUtils
from utils.time_utils import TimeUtils


class SessionService:
    @staticmethod
    def get_sessions():
        return Session.query.all()

    @staticmethod
    def get_session(year: str, grand_prix: str, session_identifier: str):
        session = SessionService.create_session(year, grand_prix, session_identifier)

        return session

    @staticmethod
    def get_session_result(year: str, grand_prix: str, session_identifier: str):
        session = SessionService.create_session(year, grand_prix, session_identifier)

        is_session_results_exist = SessionResults.query.filter_by(
            session_id=session.id
        ).first()

        if is_session_results_exist is not None:
            session_results = SessionResults.query.filter_by(
                session_id=session.id
            ).order_by(SessionResults.position)

            return session_results

        session_results = SessionService.create_session_results(
            session, year, grand_prix, session_identifier
        )

        return session_results

    @staticmethod
    def create_session_results(
        session: Session, year: str, grand_prix: str, session_identifier: str
    ):
        loaded_session = FastF1Service.get_loaded_session(
            year, grand_prix, session_identifier
        )
        laps = loaded_session.laps

        for index, row in loaded_session.results.iterrows():
            driver = DriverService.get_driver(
                year, row.FullName, row.Abbreviation, row.TeamName
            )
            best_lap = LapsService.get_best_lap(session.id, laps, driver)

            try:
                session_result_model = SessionResults(
                    position=row.Position,
                    driver_id=driver.id,
                    session_id=session.id,
                    best_lap_id=best_lap.id,
                    best_lap=best_lap,
                    qualifying_1=TimeUtils.format_lap_time(row.Q1),
                    qualifying_2=TimeUtils.format_lap_time(row.Q2),
                    qualifying_3=TimeUtils.format_lap_time(row.Q3),
                )
            except AttributeError as err:
                print(err)
                continue

            try:
                db.session.add(session_result_model)
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                print("Session Result Data already exist")

        session_results = SessionResults.query.filter_by(
            session_id=session.id
        ).order_by(SessionResults.position)

        if session_identifier in ["FP1", "FP2", "FP3"]:
            session_results_list: list[SessionResults] = sorted(
                session_results.all(), key=lambda r: r.best_lap.lap_time
            )

            for index, result in enumerate(session_results_list):
                result.position = index + 1
                print(index, result.best_lap.lap_time, result.driver.full_name)

            db.session.commit()

        return session_results

    @staticmethod
    def create_session(year: str, grand_prix: str, session_identifier: str):
        result = Session.query.filter_by(
            year=year, grand_prix=grand_prix, session_identifier=session_identifier
        ).first()

        if result is not None:
            return result

        session = FastF1Service.get_session(year, grand_prix, session_identifier)

        event: Event = EventService.get_event(year, grand_prix)

        session_model = Session(
            year=year,
            grand_prix=grand_prix,
            session_identifier=session_identifier,
            session_name=session.name,
            session_date=DateUtils.convert_date_to_string(session.date),
            event_id=event.id,
            circuit_photo_url=PathUtils.get_circuit_image_url(event.event_name),
        )
        db.session.add(session_model)
        db.session.commit()

        return session_model
