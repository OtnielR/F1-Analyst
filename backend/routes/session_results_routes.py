from flask import Blueprint

from schemas.session_result_schema import SessionResultSchema

session_results_bp = Blueprint(
    "session_results", __name__, url_prefix="/session_results"
)
session_results_schema = SessionResultSchema()
session_results_list_schema = SessionResultSchema(many=True)


@session_results_bp.route("/", methods=["GET"])
def get_session_results():
    pass
