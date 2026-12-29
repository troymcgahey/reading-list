# Reading List

A small local, single-user reading list built with Flask, HTML templates,
plain CSS, and SQLite.

## Requirements

- Python 3.11 or newer
- `pip`

## Set up locally

From the repository root on macOS or Linux:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the app

With the virtual environment active:

```sh
flask --app app run
```

Open <http://127.0.0.1:5000/>. On first startup, the app creates
`instance/reading-list.sqlite3` and its table. This local database retains
reading items and read status across application restarts. Stop the local
server with Ctrl+C.

The Flask development server is for local use only; deployment is outside the
scope of this version.

## Run tests

With the virtual environment active:

```sh
python -m unittest discover -s tests -v
```

Tests use temporary SQLite databases and do not modify the personal database
in `instance/`.
