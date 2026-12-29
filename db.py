import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        database = current_app.config["DATABASE"]
        g.db = sqlite3.connect(database)
        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(error=None):
    database = g.pop("db", None)

    if database is not None:
        database.close()


def init_db(app):
    with app.app_context():
        with app.open_resource("schema.sql") as schema:
            get_db().executescript(schema.read().decode("utf-8"))


def init_app(app):
    app.teardown_appcontext(close_db)
