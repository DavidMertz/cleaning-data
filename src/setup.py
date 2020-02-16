import os
from glob import glob
from datetime import date, timedelta
import numpy as np
import pandas as pd
import dask
import psycopg2
from sqlalchemy import create_engine

import warnings
warnings.simplefilter('ignore')

# PostgreSQL configuration
user = 'cleaning'
pwd = 'data'
host = 'localhost'
port = '5432'  
db = 'dirty'
engine = create_engine(f'postgresql://{user}:{pwd}@{host}:{port}/{db}')
con = psycopg2.connect(database=db, host=host, user=user, password=pwd)

# A bit of setup for monochrome book; not needed for most work
from cycler import cycler
import matplotlib.pyplot as plt
monochrome = (cycler('color', ['k', '0.5']) * 
              cycler('linestyle', ['-', '-.', ':']))
plt.rcParams['axes.prop_cycle'] = monochrome

def make_dask_data():
    df = dask.datasets.timeseries()
    if not os.path.exists('data/dask'):
        os.mkdir('data/dask')
    df.to_csv('data/dask/*.csv', 
              name_function=lambda i: str(date(2000, 1, 1) + 
                                         i * timedelta(days=1)))
    
def dask_to_postgres():
    "Put some data into postgres.  Assumes Dask data was generated"
    df = pd.read_csv('data/dask/2000-01-02.csv', parse_dates=['timestamp'])
    df.to_sql('dask_sample', engine, if_exists='replace')
    sql = """
        ALTER TABLE dask_sample
        ALTER COLUMN id TYPE smallint,
        ALTER COLUMN name TYPE char(10),
        ALTER COLUMN x TYPE decimal(6, 3),
        ALTER COLUMN y TYPE real,
        ALTER COLUMN index TYPE integer;"""
    cur = con.cursor()
    cur.execute(sql)
    describe = """
        SELECT column_name, data_type, numeric_precision, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name='dask_sample';"""
    cur.execute(describe)
    for tup in cur:
        print(f"{tup[0]}: {tup[1]} ({tup[2] or tup[3]})")
    