# Quickstart: Reading List App

This local setup uses a virtual environment and does not require an account,
external service, or separate database server.

## Requirements

- Python 3.11 or newer (the planning workspace currently has Python 3.14.2).
- `pip`, included with standard Python installations.

## Create an environment and install Flask

From the repository root, on macOS or Linux:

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

## Run the application

```sh
flask --app app run
```

Open <http://127.0.0.1:5000/> in a browser. On first startup, the app creates
the local `instance/reading-list.sqlite3` database and its table. The database
file is retained when the app is stopped and restarted.

Stop the local server with Ctrl+C. The Flask development server is for local
use only and is not a deployment configuration.

## Run automated tests

With the virtual environment active:

```sh
python -m unittest discover -s tests -v
```

Tests use temporary database files and do not read or modify the personal
database in `instance/`.
