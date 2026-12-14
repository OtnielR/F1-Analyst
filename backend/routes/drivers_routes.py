from flask import Blueprint

from schemas.drivers_schema import DriversSchema
from service.driver_service import DriverService

drivers_bp = Blueprint("drivers", __name__, url_prefix="/drivers")
drivers_schema = DriversSchema()
drivers_list_schema = DriversSchema(many=True)


@drivers_bp.route("/", methods=["GET"])
def get_drivers():
    drivers = DriverService.get_drivers()

    return drivers_list_schema.dump(drivers)
