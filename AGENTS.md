# Reading List Development Guidelines

Project guidance synchronized with feature plans. Last updated: 2026-12-28

## Active Technologies

- Python 3.11+
- Flask 3.1.x
- SQLite through Python's standard-library `sqlite3`
- Server-rendered HTML templates and plain CSS

## Project Structure

```text
app.py
db.py
schema.sql
requirements.txt
.gitignore
templates/
static/
tests/
instance/  # local database; ignored by Git
specs/
```

## Commands

- Run locally: `flask --app app run`
- Run tests: `python -m unittest discover -s tests -v`

## Code Style

- Keep the implementation small; avoid unnecessary layers and dependencies.
- Validate all form input on the server before writing to SQLite.
- Use server-rendered templates and plain CSS; do not add a frontend framework.

## Recent Changes

- `001-reading-list-app`: planned a single-user reading list with local SQLite
  persistence, add/list/read flows, and focused automated tests.

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
