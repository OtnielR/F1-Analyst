from flask import Blueprint, request
from marshmallow import ValidationError
from schemas.season_schema import SeasonSchema
from service.season_service import SeasonService

season_bp = Blueprint("season", __name__, url_prefix="/season")
season_schema = SeasonSchema()
season_list_schema = SeasonSchema(many=True)


@season_bp.route("/", methods=["GET"])
def get_seasons():
    seasons = SeasonService.get_all()
    return season_list_schema.dump(seasons)


@season_bp.route("/details", methods=["POST"])
def get_season():
    year = request.json.get("year")

    if year is None:
        return {"error": "year is required"}, 400

    season = SeasonService.get_by_year(year)

    if not season:
        return [], 200

    return season_schema.dump(season)


@season_bp.route("/", methods=["POST"])
def post_season():
    try:
        data = season_schema.load(request.get_json())
    except ValidationError as err:
        return err.messages, 400

    season = SeasonService.create(data["year"])

    return season_schema.dump(season)
