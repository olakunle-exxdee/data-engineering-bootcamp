#!/usr/bin/env python
# coding: utf-8

"""
Module to ingest CSV data into a Postgres database.
Downloads a CSV from a URL and loads it in chunks.
"""

import os

import pandas as pd
from sqlalchemy import create_engine


def main(params):
    """
    Ingest CSV data into a Postgres table.

    Args:
        params: Command-line arguments with database connection info and CSV URL.
    """
    user = params.user
    password = params.password
    host = params.host
    port = int(params.port)
    database = params.database
    table_name = params.table_name
    url = params.url

    csv_name = "output.csv.gz"

    # Download the CSV file
    os.system(f"wget -O {csv_name} {url}")

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

    # Read the CSV in chunks
    df_iter = pd.read_csv(csv_name, iterator=True, chunksize=100000)

    # Create table with correct schema
    df = next(df_iter)
    df.tpep_pickup_datetime = pd.to_datetime(df.tpep_pickup_datetime)
    df.tpep_dropoff_datetime = pd.to_datetime(df.tpep_dropoff_datetime)
    df.head(n=0).to_sql(
        table_name,
        con=engine,
        if_exists="replace",
    )

    # Insert the first chunk
    df.to_sql(
        table_name,
        con=engine,
        if_exists="append",
    )
