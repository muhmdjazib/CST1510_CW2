"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ----------------

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)

RENAME = {}                       # ugly column name -> short column name
KEEP = ["country", "continent", "cases", "deaths", "population"]
MUST_HAVE = ["cases", "continent"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

# ---- The functions ----------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    if not isinstance(data, (dict, list)):
        raise ValueError("The API response must be a JSON object or list.")
    if records_key and (not isinstance(data, dict) or records_key not in data):
        raise ValueError(f"The API response does not contain '{records_key}'.")
    records = data[records_key] if records_key else data
    if not isinstance(records, list):
        raise ValueError("The API response does not contain a list of records.")
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)
    missing_columns = sorted(set(KEEP) - set(df.columns))
    if missing_columns:
        raise ValueError(f"The API data is missing expected columns: {', '.join(missing_columns)}")
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        try:
            table = make_table(data, RECORDS_KEY)
            table = tidy_data(table)
        except ValueError as error:
            print("Could not prepare the API data:", error)
        else:
            print(table.head())
            save_data(table, RAW_FILE)
