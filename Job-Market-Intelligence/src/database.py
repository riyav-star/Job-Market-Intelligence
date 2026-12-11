"""PostgreSQL connection and queries."""
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def get_engine():
    """Create a PostgreSQL database connection."""
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL is not set in your .env file.")
    # Use the psycopg2 driver listed in requirements.txt.
    database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)
    return create_engine(database_url)


def execute_query(query):
    """Run a SELECT query and return a DataFrame."""
    with get_engine().connect() as connection:
        return pd.read_sql(text(query), connection)


def load_postings():
    """One row per posting, with raw and standardized company and skills."""
    return execute_query("SELECT * FROM posting_features ORDER BY posting_id")
