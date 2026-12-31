"""Set up the PostgreSQL database used by the book's notebooks.

This module adapts the database-creation functions from the v1 setup
module to psycopg 3.  It expects a local PostgreSQL server with a
``cleaning`` role and a ``dirty`` database, created beforehand::

    sudo -u postgres psql -c "CREATE USER cleaning WITH PASSWORD 'data';"
    sudo -u postgres psql -c "CREATE DATABASE dirty OWNER cleaning;"

Run everything with::

    uv run python -m src.db_setup
"""

import io
import os
from datetime import date, timedelta

import numpy as np
import polars as pl
import psycopg

# PostgreSQL configuration (the book's template, via psycopg 3)
USER = "cleaning"
PWD = "data"
HOST = "localhost"
PORT = 5432
DB = "dirty"


def connect_local():
    """Connect to the local PostgreSQL database used throughout the book."""
    return psycopg.connect(
        host=HOST, port=PORT, dbname=DB, user=USER, password=PWD
    )


def _load_csv(cur, table, df):
    """Load a DataFrame into a (pre-created) table via COPY."""
    with cur.copy(
        f"COPY {table} FROM STDIN WITH (FORMAT csv, HEADER)"
    ) as copy:
        copy.write(df.write_csv())


def make_missing(con=None):
    """Create the 'missing' table used in chapter 4."""
    close = con is None
    con = con or connect_local()
    with con.transaction():
        cur = con.cursor()
        cur.execute("DROP TABLE IF EXISTS missing")
        cur.execute("CREATE TABLE missing (a REAL, b CHAR(10))")
        cur.execute(
            """
            INSERT INTO missing(a, b) VALUES
              ('NaN', 'Not number'),
              (1.23, 'A number'),
              (NULL, 'A null'),
              (3.45, 'Santiago'),
              (6.78, ''),
              (9.01, NULL)
            """
        )
        cur.execute("SELECT * FROM missing")
        rows = cur.fetchall()
    if close:
        con.close()
    return rows


def make_multicsv_data(seed=1):
    """Regenerate the ``data/multicsv`` CSV family (30 daily files).

    Uses ``dask.datasets.timeseries()`` with a seed so the generated
    data is reproducible.  Note that regenerating produces different
    random values than the currently committed fixtures; the shape
    (columns, row counts, date range) is the same.  This is not called
    by ``setup_all()`` — run it explicitly only when you intend to
    replace the fixture data.
    """
    import dask

    df = dask.datasets.timeseries(seed=seed)
    # Keep timestamp as the index so that to_csv writes it as the
    # leading column, matching the committed fixtures
    # (timestamp,id,name,x,y).
    df = df[["id", "name", "x", "y"]]
    os.makedirs("data/multicsv", exist_ok=True)
    df.to_csv(
        "data/multicsv/*.csv",
        name_function=lambda i: str(
            date(2000, 1, 1) + i * timedelta(days=1)
        ),
    )


def multicsv_to_postgres(con=None):
    """Put the sample timeseries data into postgres.

    Reads the ``data/multicsv`` CSV family (same shape as the Dask
    timeseries the v1 setup generated: timestamp, id, name, x, y).
    """
    close = con is None
    con = con or connect_local()
    df = pl.read_csv("data/multicsv/2000-01-02.csv")
    # Rows 3456 through 5678 inclusive (2223 rows), with the original
    # row number kept as the "index" column.  The multicsv columns are
    # already in timestamp,id,name,x,y order, so after adding "index"
    # they line up positionally with the CREATE TABLE below.
    df = (
        df.with_row_index("index")
        .slice(3456, 5678 - 3456 + 1)
        .select(["index", "timestamp", "id", "name", "x", "y"])
    )
    out = io.StringIO()
    with con.transaction():
        cur = con.cursor()
        cur.execute("DROP TABLE IF EXISTS multicsv")
        cur.execute(
            """
            CREATE TABLE multicsv (
                "index" integer,
                "timestamp" timestamp,
                "id" smallint,
                "name" char(10),
                "x" numeric(6, 3),
                "y" real
            )
            """
        )
        _load_csv(cur, "multicsv", df)
        cur.execute(
            """
            SELECT column_name, data_type, numeric_precision,
                   character_maximum_length
            FROM information_schema.columns
            WHERE table_name='multicsv'
            ORDER BY ordinal_position"""
        )
        for tup in cur:
            print(
                f"{tup[0]}: {tup[1]} ({tup[2] or tup[3]})", file=out
            )
        cur.execute("SELECT count(*) FROM multicsv")
        print("Rows:", cur.fetchone()[0], file=out)
    if close:
        con.close()
    return out.getvalue()


def make_bad_amtrak(con=None):
    """Create deliberately truncated data (chapter 1)."""
    close = con is None
    con = con or connect_local()
    stations = pl.read_csv("data/AMTRAK-Stations-Database_2012.csv")
    rng = np.random.default_rng(1)
    visitors = np.clip(
        rng.integers(0, 35_000, stations.height), 0, 2**15 - 1
    )
    df = (
        stations
        .select(["Code", "StationName", "City", "State"])
        .with_columns(
            pl.Series("Visitors", visitors),
            # Keep only the part before the first ", " and truncate to
            # 20 characters (deliberately creating a truncation problem).
            pl.col("StationName")
            .str.split(", ")
            .list.first()
            .str.slice(0, 20),
        )
    )
    out = io.StringIO()
    with con.transaction():
        cur = con.cursor()
        cur.execute("DROP TABLE IF EXISTS bad_amtrak")
        cur.execute(
            """
            CREATE TABLE bad_amtrak (
                "Code" text,
                "StationName" char(20),
                "City" text,
                "State" text,
                "Visitors" smallint
            )
            """
        )
        _load_csv(cur, "bad_amtrak", df)
        cur.execute(
            """
            SELECT column_name, data_type, numeric_precision,
                   character_maximum_length
            FROM information_schema.columns
            WHERE table_name='bad_amtrak'
            ORDER BY ordinal_position"""
        )
        for tup in cur:
            print(
                f"{tup[0]}: {tup[1]} ({tup[2] or tup[3]})", file=out
            )
        cur.execute("SELECT count(*) FROM bad_amtrak")
        print("Rows:", cur.fetchone()[0], file=out)
    if close:
        con.close()
    return out.getvalue()


def setup_all():
    """Create all tables used by the notebooks."""
    con = connect_local()
    try:
        print("=== missing ===")
        for row in make_missing(con):
            print(row)
        print("=== multicsv ===")
        print(multicsv_to_postgres(con))
        print("=== bad_amtrak ===")
        print(make_bad_amtrak(con))
    finally:
        con.close()


if __name__ == "__main__":
    setup_all()