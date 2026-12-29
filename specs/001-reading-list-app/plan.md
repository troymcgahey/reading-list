# Implementation Plan: Reading List App

**Branch**: `001-reading-list-app` | **Date**: 2026-12-28 | **Spec**: [spec.md](./spec.md)
**Input**: Clarified feature specification for a local, single-user reading list.

## Summary

Build a small server-rendered Flask application for adding and viewing reading
items, marking items read, and retaining them across restarts. Store items in
a local SQLite file. Validate titles and optional HTTP/HTTPS URLs on the
server, preserve submitted values on validation errors, and cover the
acceptance scenarios with Flask's test client and Python's standard-library
`unittest`.

## Technical Context

**Language/Version**: Python 3.11+ (workspace interpreter: Python 3.14.2)

**Primary Dependencies**: Flask 3.1.x; Python standard library otherwise

**Storage**: SQLite through Python's `sqlite3` module; local file in `instance/`

**Testing**: `unittest` with Flask's test client

**Target Platform**: Local development on platforms with supported Python and SQLite

**Project Type**: Single-project, server-rendered web application

**Performance Goals**: No throughput target for a single local user; list reads
and writes should complete as ordinary local page interactions.

**Constraints**: Flask, HTML templates, plain CSS, SQLite; no frontend
framework, remote service, accounts, or deployment work.

**Scale/Scope**: One local user and a personal reading list; no multi-user or
sync requirements.

## Constitution Check

**Before Phase 0**

- **Simplicity**: PASS — use one Flask application module and one small SQLite
  helper module; no service, repository, or frontend framework layers.
- **Validate User Input**: PASS — validate title and URL on the server before
  insertion; invalid submissions do not mutate data.
- **Test Core Behaviors**: PASS — test user-visible behaviors and validation
  with Flask's test client, including persistence across app recreation.
- **Easy Local Setup**: PASS — use a local SQLite file initialized
  automatically; document install, run, and test commands.
- **Technology constraints**: PASS — Flask, server-rendered templates, plain
  CSS, and SQLite only.

**After Phase 1 design**

- **Simplicity**: PASS — the design uses a small number of root-level modules,
  one table, and no migration framework or extra runtime dependency.
- **Validate User Input**: PASS — form validation is explicit and server-side;
  SQL values use bound parameters.
- **Test Core Behaviors**: PASS — the planned test suite covers add/list,
  validation feedback and preserved values, empty state, duplicate allowance,
  read status, and persistence.
- **Easy Local Setup**: PASS — setup requires a virtual environment and one
  requirements installation; first app start creates the database.
- **Technology constraints**: PASS — all planned presentation, routing, and
  storage use the mandated stack.

## Project Structure

### Documentation (this feature)

```text
specs/001-reading-list-app/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── routes.md
```

### Source Code (repository root)

```text
app.py
db.py
schema.sql
requirements.txt
.gitignore
templates/
└── index.html
static/
└── style.css
tests/
└── test_app.py
instance/
└── reading-list.sqlite3  # created locally; ignored by Git
```

**Structure Decision**: Keep this as a single root-level Flask application.
`app.py` owns the application factory and the three page/form routes; `db.py`
owns connection lifecycle and initialization; `schema.sql` defines the one
table. One template renders the list, form, validation errors, and empty state.
One test module covers the user journeys through Flask's test client. No
package hierarchy, blueprints, ORM, repository layer, migration framework, or
JavaScript is needed for this scope.

## Routes and Form Handling

- `GET /` renders the list ordered by creation time descending, with item ID
  descending as a stable tie-breaker. It renders a helpful empty state when
  there are no rows.
- `POST /items` accepts `title` and optional `url`. It trims title whitespace,
  rejects an empty result, and validates any non-blank URL. Invalid data
  re-renders the page with field-specific errors and the original submitted
  field values; it does not insert a row. A valid submission inserts one row
  and redirects to `/` (Post/Redirect/Get). Duplicate items are inserted as
  independent rows.
- `POST /items/<item_id>/read` changes an unread item to read and redirects to
  `/`. Repeating the action is harmless; no route changes an item back to
  unread. An unknown ID returns not found.
- Use normal HTML forms and Flask/Jinja rendering. Show explicit Read/Unread
  text in addition to styling, so status does not depend on color alone.

## Validation and Persistence

- Apply server-side validation regardless of browser hints. Strip leading and
  trailing title whitespace for a valid submission; reject whitespace-only
  titles.
- For a non-blank URL, require an absolute URL with an HTTP or HTTPS scheme and
  a hostname. Reject malformed values and whitespace; do not make a network
  request to test whether a URL is reachable.
- Keep original form values in the error response. Do not write an item for a
  failed submission.
- Store data in `instance/reading-list.sqlite3`. Create the parent directory
  and run an idempotent `CREATE TABLE IF NOT EXISTS` schema initialization
  when the application is created. There is no separate setup command.
- Use a request-scoped SQLite connection, close it during Flask app-context
  teardown, commit successful writes, and use bound SQL parameters.
- Use `created_at` plus descending item ID to keep newest-first ordering
  deterministic when timestamps tie. No uniqueness constraint is added.

## Automated Test Coverage

Use `unittest` and Flask's test client, configuring each test app with a
temporary database file. Cover at least:

- Empty list and its add-item guidance.
- Add with and without a URL; newest-first ordering.
- Title trimming and rejection of empty/whitespace-only titles.
- Valid HTTP/HTTPS URLs and rejection of unsupported or malformed URLs.
- Validation feedback, preservation of submitted values, and no insert on
  invalid data.
- Duplicate title/URL submissions remain separate list items.
- Read/unread presentation, marking read, repeated marking, and no reverse
  transition.
- Item and read-status persistence after constructing a new app against the
  same database file.

## Local Setup

The planned quickstart is [quickstart.md](./quickstart.md). It creates a
virtual environment, installs the single runtime dependency, starts Flask on
the loopback interface, and runs tests with `python -m unittest`.

## Decisions for User Review

These are not blockers to the plan, but the spec does not decide them:

| Decision | Recommended default | Why review may matter |
|----------|---------------------|-----------------------|
| How a saved URL is presented | Render it as a clickable link that opens in the current tab | The spec requires showing the URL but does not state whether it is a link. |
| Minimum supported Python version | Python 3.11+; the current workspace has Python 3.14.2 | A different support floor changes which local Python installations can run the app. |

The test-runner choice is `unittest` to avoid adding a development dependency.
Flask's documentation commonly demonstrates `pytest`; changing to it is easy
but adds a dependency and is not required for Flask's test client.

## Complexity Tracking

No constitution violations or additional architectural complexity.
