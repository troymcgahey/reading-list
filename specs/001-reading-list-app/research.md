# Research: Reading List App

**Date**: 2026-12-28
**Scope**: Resolve implementation choices needed for the plan without expanding
the clarified feature scope.

## Decisions

### Flask application shape

- **Decision**: Use a small application factory in `app.py` and configure
  database location through app configuration.
- **Rationale**: A factory lets tests create isolated app instances with
  temporary databases while keeping the production entry point simple.
- **Alternatives considered**: A module-global app is slightly shorter, but
  makes test configuration and isolated app recreation less direct.
- **Reference**: [Flask application factories](https://flask.palletsprojects.com/en/stable/patterns/appfactories/)

### SQLite connection lifecycle and initialization

- **Decision**: Use Python's built-in `sqlite3`, keep one connection in
  Flask's request/app context, close it at teardown, and initialize the
  idempotent schema when the app is created.
- **Rationale**: SQLite needs no separate service, and Flask documents a
  request-scoped connection pattern using `g`. Automatic initialization
  avoids a separate first-run command for a local learning app.
- **Alternatives considered**: A CLI-only `init-db` command is explicit, but
  requires an extra setup step. An ORM or migration tool is unnecessary for
  one table and version one.
- **References**: [Flask database tutorial](https://flask.palletsprojects.com/en/stable/tutorial/database/);
  [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)

### Forms and routes

- **Decision**: Use server-rendered HTML form routes and Post/Redirect/Get for
  valid submissions. Return the form with a 400 response on validation errors,
  preserving submitted values and showing field-specific feedback.
- **Rationale**: This meets the user journeys without adding JavaScript or a
  separate API. Redirecting after valid POST avoids accidental resubmission
  on refresh.
- **Alternatives considered**: A JSON API or client-side form handling adds
  complexity without serving the local single-user scope.

### Input validation

- **Decision**: Strip surrounding title whitespace, reject a title that is
  blank afterward, and validate a non-blank URL using Python's `urllib.parse`
  with explicit HTTP/HTTPS scheme and hostname checks. Reject malformed
  parsing and whitespace around or within a non-blank URL. Treat a
  whitespace-only URL as absent. Do not trim URLs or test remote reachability.
- **Rationale**: `urlsplit` is in the standard library and provides URL
  components, but parsing alone is not a complete validity policy. Explicit
  checks enforce the clarified contract without an extra URL library or
  network dependency.
- **Alternatives considered**: Accepting all schemes conflicts with the
  clarified spec. A third-party validator or network request adds dependencies
  or unpredictable behavior and is unnecessary for saving links.
- **Reference**: [Python urllib.parse](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urlsplit)

### Automated testing

- **Decision**: Use `unittest` and Flask's built-in test client.
- **Rationale**: The test client exercises routes without starting a server;
  `unittest` avoids adding a test-runner dependency to this small project.
- **Alternatives considered**: `pytest` has concise fixtures and is used in
  Flask documentation examples, but it introduces another package. It remains
  a reasonable alternative if the user prefers it.
- **Reference**: [Flask testing](https://flask.palletsprojects.com/en/stable/testing/)

### Database model and ordering

- **Decision**: Store each reading item as a row with an integer ID, title,
  nullable URL, boolean-like read flag, and creation timestamp. Do not add a
  uniqueness constraint. Order by timestamp descending, then ID descending.
- **Rationale**: This reflects the spec's item attributes, preserves duplicate
  submissions, and provides deterministic newest-first ordering.
- **Alternatives considered**: Unique title or title/URL keys contradict the
  recorded duplicate policy. Timestamp-only ordering may be ambiguous when
  multiple rows have the same timestamp.

## Environment Baseline

The planning workspace reports Python 3.14.2. The plan recommends declaring a
Python 3.11+ baseline for implementation and local setup. This is the selected
support floor for the project.
