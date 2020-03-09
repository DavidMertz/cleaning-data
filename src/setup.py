import os
import io
from glob import glob
from datetime import date, timedelta
from pprint import pprint
import numpy as np
import pandas as pd
import dask
import psycopg2
from sqlalchemy import create_engine
from sklearn.datasets import load_digits

# Do not display warnings
import warnings
warnings.simplefilter('ignore')

# Only show 8 rows from large DataFrame
pd.options.display.max_rows = 8

# PostgreSQL configuration
def connect():
    user = 'cleaning'
    pwd = 'data'
    host = 'localhost'
    port = '5432'  
    db = 'dirty'
    con = psycopg2.connect(database=db, host=host, user=user, password=pwd)
    engine = create_engine(f'postgresql://{user}:{pwd}@{host}:{port}/{db}')
    return con, engine

con, engine = connect()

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
    out = io.StringIO()
    df = pd.read_csv('data/dask/2000-01-02.csv', parse_dates=['timestamp'])
    df = df.loc[3456:5678]
    df.to_sql('dask_sample', engine, if_exists='replace')
    sql = """
        ALTER TABLE dask_sample
        ALTER COLUMN id TYPE smallint,
        ALTER COLUMN name TYPE char(10),
        ALTER COLUMN x TYPE decimal(6, 3),
        ALTER COLUMN y TYPE real,
        ALTER COLUMN index TYPE integer;
        """
    cur = con.cursor()
    cur.execute(sql)
    cur.execute('COMMIT;')
    describe = """
        SELECT column_name, data_type, numeric_precision, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name='dask_sample';"""
    cur.execute(describe)
    for tup in cur:
        print(f"{tup[0]}: {tup[1]} ({tup[2] or tup[3]})", file=out)
    cur.execute("SELECT count(*) FROM dask_sample")
    print("Rows:", cur.fetchone()[0], file=out)
    return out.getvalue()
    
def make_bad_amtrak():
    "Create deliberately truncated data"
    out = io.StringIO()
    df = pd.read_csv('data/AMTRAK-Stations-Database_2012.csv')
    df = df[['Code', 'StationName', 'City', 'State']]
    df['Visitors'] = np.random.randint(0, 35_000, 973)
    df['StationName'] = df.StationName.str.split(', ', expand=True)[0]
    df['StationName'] = df.StationName.str[:20]
    df['Visitors'] = np.clip(df.Visitors, 0, 2**15-1)
    df.to_sql('bad_amtrak', engine, if_exists='replace', index=False)
    sql = """
        ALTER TABLE bad_amtrak
        ALTER COLUMN "StationName" TYPE char(20),
        ALTER COLUMN "Visitors" TYPE smallint;    
        """
    cur = con.cursor()
    cur.execute(sql)
    cur.execute('COMMIT;')
    describe = """
        SELECT column_name, data_type, numeric_precision, character_maximum_length
        FROM information_schema.columns 
        WHERE table_name='bad_amtrak';"""
    cur.execute(describe)
    for tup in cur:
        print(f"{tup[0]}: {tup[1]} ({tup[2] or tup[3]})", file=out)
    cur.execute("SELECT count(*) FROM bad_amtrak")
    print("Rows:", cur.fetchone()[0], file=out)
    return out.getvalue() 
    
def make_h5_hierarchy():
    import h5py
    np.random.seed(1)  # Make the notebook generate same random data
    f = h5py.File('data/hierarchy.h5', 'w')
    f.create_dataset('/deeply/nested/group/my_data', 
                     (10, 10, 10, 10), dtype='i')
    f.create_dataset('deeply/path/elsewhere/other', (20,), dtype='i')
    f.create_dataset('deeply/path/that_data', (5, 5), dtype='f')
    dset = f['/deeply/nested/group/my_data']
    np.random.seed(seed=1)
    dset[...] = np.random.randint(-99, 99, (10, 10, 10, 10))
    dset.attrs['author'] = 'David Mertz'
    dset.attrs['citation'] = 'Cleaning Data Book'
    dset.attrs['shape_type'] = '4-D integer array'
    f.close()

    

def make_corrupt_digits():
    from sklearn.datasets import load_digits
    import random as r
    r.seed(1)
    digits = load_digits().images[:50]
    for digit in digits:
        for _ in range(3):
            x, y = r.randint(0, 7), r.randint(0, 7)
            digit[x, y] = -1
    np.save('data/digits.npy', digits.astype(np.int8))
    
digits = np.load('data/digits.npy')

def show_digits(digits=digits, x=3, y=3):
    "Display of 'corrupted numerals'"
    from matplotlib.colors import ListedColormap
    from matplotlib import cm
    if digits.min() >= 0:
        newcm = cm.get_cmap('Greys', 17)
    else:
        gray = cm.get_cmap('Greys', 18)
        newcolors = gray(np.linspace(0, 1, 18))
        newcolors[:1, :] = np.array([1.0, 0.9, 0.9, 1])
        newcm = ListedColormap(newcolors)

    fig, axes = plt.subplots(x, y, figsize=(x*4, y*4),
                      subplot_kw={'xticks':(), 'yticks': ()})
    
    for ax, img in zip(axes.ravel(), digits):
        ax.imshow(img, cmap=newcm)
        for i in range(8):
            for j in range(8):
                if img[i, j] == -1:
                    s = "╳"
                    c = "k"
                else:
                    s = str(img[i, j])
                    c = "k" if img[i, j] < 8 else "w"
                text = ax.text(j, i, s, color=c,
                               ha="center", va="center")
                    
