import flask_sqlalchemy

db = flask_sqlalchemy.SQLAlchemy()


def init_db(app):
    db.init_app(app)

    with app.app_context():
        db.create_all()
