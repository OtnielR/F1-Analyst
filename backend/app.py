from flask import Flask
from flask_cors import CORS

from config.db import init_db
from routes.drivers_routes import drivers_bp
from routes.event_routes import event_bp
from routes.season_routes import season_bp
from routes.session_routes import session_bp
from routes.track_routes import track_bp


def create_app():
    app = Flask(__name__)

    # SQLALCHEMY CONFIG

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    init_db(app)

    # Register Blueprint

    app.register_blueprint(session_bp)
    app.register_blueprint(season_bp)
    app.register_blueprint(event_bp)
    app.register_blueprint(drivers_bp)
    app.register_blueprint(track_bp)

    # CORS

    CORS(app, origins=["http://localhost:5173"])

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
