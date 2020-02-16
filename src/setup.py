import os
from glob import glob
from datetime import date, timedelta
import numpy as np
import pandas as pd
import dask
import warnings
warnings.simplefilter('ignore')

# A bit of setup for monochrome book; not needed for most work
from cycler import cycler
import matplotlib.pyplot as plt
monochrome = (cycler('color', ['k', '0.5']) * 
              cycler('linestyle', ['-', '-.', ':']))
plt.rcParams['axes.prop_cycle'] = monochrome

def make_temp_data():
    df = dask.datasets.timeseries()
    if not os.path.exists('data/dask'):
        os.mkdir('data/dask')
    df.to_csv('data/dask/*.csv', 
              name_function=lambda i: str(date(2000, 1, 1) + 
                                         i * timedelta(days=1)))
    

