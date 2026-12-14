from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from schemas.session_result_schema import SessionResultSchema
from schemas.session_schema import SessionSchema
from service.session_service import SessionService

session_bp = Blueprint("session", __name__, url_prefix="/session")
session_schema = SessionSchema()
session_list_schema = SessionSchema(many=True)
session_results_schema = SessionResultSchema()
session_results_list_schema = SessionResultSchema(many=True)


@session_bp.route("/", methods=["GET"])
def get_sessions():
    sessions = SessionService.get_sessions()
    return jsonify([session.to_dict() for session in sessions])


@session_bp.route("/details", methods=["POST"])
def get_session():
    try:
        data = session_schema.load(request.json)
    except ValidationError as err:
        return err.messages, 400

    year = str(data["year"])
    grand_prix = str(data["grand_prix"])
    session_identifier = str(data["session_identifier"])

    result = SessionService.get_session(year, grand_prix, session_identifier)

    return session_schema.dump(result)


@session_bp.route("/results", methods=["POST"])
def get_session_results():
    try:
        data = session_schema.load(request.json)
    except ValidationError as err:
        return err.messages, 400

    year = str(data["year"])
    grand_prix = str(data["grand_prix"])
    session_identifier = str(data["session_identifier"])

    result = SessionService.get_session_result(year, grand_prix, session_identifier)

    return session_results_list_schema.dump(result)
