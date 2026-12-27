# COVID-19 Data Dashboard App

A Streamlit application for exploring COVID-19 statistics from different countries and continents of the world. It lets a registered user search the data, view dashboard metrics and charts, and safely add, edit or remove records. The Ask AI page answers questions from a short summary of the currently stored dataset.

**Data source:** [disease.sh country statistics API](https://disease.sh/docs/#/COVID-19/get_v3_covid_19_countries). The project uses the `country`, `continent`, `cases`, `deaths` and `population` fields.

## Features

- Fetches and checks data from a public API before saving it as a CSV file.
- Registers and authenticates users with bcrypt password hashes.
- Stores users and records in SQLite using parameterised queries for values.
- Protects the Data, Dashboard, Manage and Ask AI pages until a user signs in.
- Supports searching, sorting and full create, read, update and delete operations.
- Uses `DatasetProfile`, an application class that keeps shared dataset facts, missing-value checks and category summaries together.
- Includes 15 automated tests that run without an API key or internet connection.

## Run locally

Use Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate             # Windows: .venv\\Scripts\\activate
python -m pip install -r requirements.txt
python fetch_data.py                   # download and validate the API data
python load_data.py                    # load CSV data into SQLite
streamlit run main.py                  # open the application
```

Open the local address shown by Streamlit. Register a new account from the home page, then use the navigation menu to open the protected pages.

## Tests

```bash
python -m pytest -q
```

The tests use temporary SQLite databases and a fake AI client. They do not change `DATA/app.db`, contact the API or require an AI key.

## Project structure

| Path | Purpose |
|---|---|
| `fetch_data.py` | Downloads, validates and saves the external data. |
| `load_data.py` | Loads the CSV into SQLite and migrates any legacy users. |
| `main.py` and `pages/` | Streamlit home page and protected application pages. |
| `app_model/` | Database, authentication, records, session, AI and dataset-profile logic. |
| `tests/test_project.py` | Offline automated tests. |
| `.streamlit/secrets.toml.example` | Safe template showing the expected secret name. |

## Security notes

Passwords are hashed with bcrypt and never stored as plain text. SQL values use `?` placeholders; column names are checked against the actual database columns before use. The `.gitignore` deliberately excludes local databases, legacy user data and secret files.
