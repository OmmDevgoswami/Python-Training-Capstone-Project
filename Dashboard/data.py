import sqlite3
from pathlib import Path

import pandas as pd
import numpy as np

DB_PATH = Path(__file__).resolve().parent.parent / "chicago_crime.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def load_crime_data():
    conn = get_connection()

    try:
        df = pd.read_sql("SELECT * FROM chicago_crime", conn)
        return df
    finally:
        conn.close()


def load_iucr_data():
    conn = get_connection()

    try:
        df = pd.read_sql("SELECT * FROM iucr", conn)
        return df
    finally:
        conn.close()


def load_yearly_report():
    conn = get_connection()

    try:
        return pd.read_sql("SELECT * FROM vw_crime_yearly", conn)
    finally:
        conn.close()


def load_category_report():
    conn = get_connection()

    try:
        return pd.read_sql("SELECT * FROM vw_crime_by_category", conn)
    finally:
        conn.close()


def prepare_crime_data():

    df = load_crime_data()

    # Standardize column names for dashboard calculations
    df.columns = df.columns.str.strip().str.lower()

    # Convert date column
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Generate date features only when not already available
    if "year" not in df.columns and "date" in df.columns:
        df["year"] = df["date"].dt.year

    if "month" not in df.columns and "date" in df.columns:
        df["month"] = df["date"].dt.month

    if "dayofweek" not in df.columns and "date" in df.columns:
        df["dayofweek"] = df["date"].dt.day_name()

    # Convert arrest values to boolean
    if "arrest" in df.columns:
        df["arrest"] = (
            df["arrest"]
            .astype(str)
            .str.strip()
            .str.lower()
            .map({
                "true": True,
                "false": False,
                "1": True,
                "0": False,
                "yes": True,
                "no": False
            })
        )

    return df


def get_category_data():

    crime_df = prepare_crime_data()
    iucr_df = load_iucr_data()

    crime_df.columns = crime_df.columns.str.strip().str.lower()
    iucr_df.columns = iucr_df.columns.str.strip().str.lower()

    # Find the matching IUCR columns
    crime_code = "iucr_code" if "iucr_code" in crime_df.columns else "iucr"
    iucr_code = "iucr_code" if "iucr_code" in iucr_df.columns else "iucr"

    if crime_code not in crime_df.columns or iucr_code not in iucr_df.columns:
        raise ValueError("Could not find matching IUCR columns in the database.")

    if "primary_type" not in iucr_df.columns:
        raise ValueError("PRIMARY_TYPE column not found in the IUCR table.")

    category_df = crime_df.merge(
        iucr_df[[iucr_code, "primary_type"]],
        left_on=crime_code,
        right_on=iucr_code,
        how="left"
    )

    return category_df


def get_summary():

    df = prepare_crime_data()

    total_records = len(df)

    total_arrests = (
        int(df["arrest"].sum())
        if "arrest" in df.columns
        else 0
    )

    arrest_rate = (
        df["arrest"].mean() * 100
        if "arrest" in df.columns
        else 0
    )

    total_communities = (
        df["community_code"].nunique()
        if "community_code" in df.columns
        else 0
    )

    year_range = "Not available"

    if "year" in df.columns and df["year"].notna().any():
        year_range = (
            f"{int(df['year'].min())}–{int(df['year'].max())}"
        )

    return {
        "total_records": total_records,
        "total_arrests": total_arrests,
        "arrest_rate": arrest_rate,
        "total_communities": total_communities,
        "year_range": year_range
    }