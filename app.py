from pathlib import Path
from urllib.parse import urlsplit

from flask import Flask, abort, redirect, render_template, request, url_for

import db


def _valid_url(value):
    if any(character.isspace() for character in value):
        return False

    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        parsed.port
    except ValueError:
        return False

    return parsed.scheme in {"http", "https"} and bool(hostname)


def _get_items():
    return db.get_db().execute(
        """
        SELECT id, title, url, is_read
        FROM reading_items
        ORDER BY created_at DESC, id DESC
        """
    ).fetchall()


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(DATABASE=Path(app.instance_path) / "reading-list.sqlite3")

    if test_config is not None:
        app.config.update(test_config)

    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    db.init_db(app)

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            items=_get_items(),
            errors={},
            form={"title": "", "url": ""},
        )

    @app.post("/items")
    def add_item():
        form = {
            "title": request.form.get("title", ""),
            "url": request.form.get("url", ""),
        }
        title = form["title"].strip()
        url_input = form["url"]
        url = None if not url_input.strip() else url_input
        errors = {}

        if not title:
            errors["title"] = "Enter a title before saving."

        if url is not None and not _valid_url(url):
            errors["url"] = "Enter a valid HTTP or HTTPS URL without whitespace."

        if errors:
            return (
                render_template(
                    "index.html",
                    items=_get_items(),
                    errors=errors,
                    form=form,
                ),
                400,
            )

        connection = db.get_db()
        connection.execute(
            "INSERT INTO reading_items (title, url) VALUES (?, ?)",
            (title, url),
        )
        connection.commit()

        return redirect(url_for("index"), code=303)

    @app.post("/items/<int:item_id>/read")
    def mark_read(item_id):
        connection = db.get_db()
        result = connection.execute(
            "UPDATE reading_items SET is_read = 1 WHERE id = ?",
            (item_id,),
        )

        if result.rowcount == 0:
            abort(404)

        connection.commit()
        return redirect(url_for("index"), code=303)

    return app
