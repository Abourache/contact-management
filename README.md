# Contact Management

A Flask web application for managing contacts and the companies they belong to. It uses a local MySQL database and provides pages to browse, search, add, edit, and delete contacts and companies.

## Features

- View and search contacts by ID, first name, or last name
- Add, edit, and delete contacts
- Add, edit, and delete companies
- Associate contacts with companies and store phone numbers, job positions, and company specializations

## Requirements

- Python 3.9 or newer
- MySQL server

## Setup

From the project folder, create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a local environment file from the example:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `DB_PASSWORD` to your local MySQL password. Set `DB_HOST`, `DB_USER`, and `DB_NAME` if your database differs from the defaults. Generate a Flask secret key with:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Put the generated value after `FLASK_SECRET_KEY=` in `.env`. Do not put real credentials in `.env.example` or commit `.env`.

## Database

The application connects to the MySQL database named `contacts` by default. It expects `contacts` and `entreprises` tables with the fields used by the application. Database records and a schema/migration script are not included in this repository; create the database and tables separately before running the app.

## Run

```powershell
python app.py
```

Open <http://localhost:5000> in your browser.

The built-in Flask server is for development only. The current app runs with debug mode enabled; do not expose it to the public internet or use it as a production server.

## Security

- Keep real database credentials and the Flask secret in your ignored local `.env` file.
- `.env.example` contains placeholders only. Database exports and local database files are also ignored by Git.
- Do not commit contact data, database dumps, or credentials.
