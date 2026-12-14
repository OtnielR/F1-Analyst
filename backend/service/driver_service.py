from config.db import db
from models.drivers import Drivers


class DriverService:
    @staticmethod
    def get_drivers():
        drivers = Drivers.query.all()
        return drivers

    @staticmethod
    def get_driver(year: str, full_name: str, code: str, team: str):
        driver = DriverService.create_driver(year, full_name, code, team)
        return driver

    @staticmethod
    def create_driver(year: str, full_name: str, code: str, team: str):
        result = Drivers.query.filter_by(year=year, full_name=full_name).first()

        if result is not None:
            return result

        driver = Drivers(year=year, full_name=full_name, code=code, team=team)

        db.session.add(driver)
        db.session.commit()

        return driver
