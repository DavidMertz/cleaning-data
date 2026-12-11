import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell(hide_code=True)
def _():
    import marimo as mo
    from src.setup import R, bash

    return R, bash, mo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    0. [Preface](Introduction.ipynb)
       1. Doing the Other 80% of the Work
       1. Types of Grime
       1. Nomenclature
       1. Typography
       1. Taxonomy
       1. Included Code
       1. Running the Book
       1. Using this Book
       1. Data Hygiene
       1. Exercises
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. [Data Ingestion – Tabular Formats](Data_Ingestion-Tabular.ipynb)
       1. Tidying Up
       1. CSV
          * Sanity Checks
          * The Good, The Bad, and The Textual Data
       1. Spreadsheets Considered Harmful
       1. SQL RDBMS
          * Massaging Data Types
          * Repeating in R
          * Where SQL Goes Wrong (And How to Notice It)
       1. Other formats
          * HDF5 and NetCDF-4
          * SQLite
          * Apache Parquet
       1. Data Frames
          * Spark/Scala
          * Panda and Derived Wrappers
          * Vaex
          * Data Frames in R (Tidyverse)
          * Data Frames in R (data.table)
          * Bash for Fun
       1. Exercises
          * Tidy Data from Excel
          * Tidy Data from SQL
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    2. [Data Ingestion – Hierarchical Formats](Data_Ingestion-Hierarchical.ipynb)
       1. JSON
          * NaN Handling and Data Types
          * JSON Lines
          * GeoJSON
          * Tidy Geography
          * JSON Schema
       1. XML
          * User Records
          * Keyhole Markup Language
       1. Configuration Files
          * INI and Flat Custom Formats
          * TOML
          * Yet Another Markup Language
       1. NoSQL Databases
          * Document-Oriented Databases
          * Key/Value Stores
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    3. [Data Ingestion – Repurposing Data Sources](Data_Ingestion-Other.ipynb)
       1. Web Scraping
          * HTML Tables
          * Non-Tabular Data
          * Command-Line Scraping
       1. Portable Document Format
       1. Image Formats
          * Pixel Statistics
          * Channel Manipulation
          * Metadata
       1. Binary Serialized Data Structures
       1. Custom Text Formats
          * A Structured Log
          * Character Encodings
       1. Exercises
          * Enhancing the NPY Parser
          * Scaping Web Traffic
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    4. [Anomaly Detection](Anomaly_Detection.ipynb)
       1. Missing data
          * SQL
          * Hierarchical Formats
          * Sentinels
       1. Miscoded Data
       1. Fixed Bounds
       1. Outliers
          * Z-Score
          * Interquartile Range
       1. Multivariate Outliers
       1. Exercises
          * A Famous Experiment
          * Misspelled Words
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    5. [Data Quality](Data_Quality.ipynb)
       1. Missing Data
       1. Biasing Trends
          * Understanding Bias
          * Internally Detectable
          * Comparison to Baselines
       1. Benford's Law
       1. Class Imbalance
       1. Normalization and Scaling
          * Applying a Machine Learning Model
          * Scaling Techniques
          * Factor and Sample Weighting
       1. Cyclicity and Autocorrelation
          * Domain Knowledge Cycles
          * Discovered Cycles
       1. Bespoke Validation
          * Collation Validation
          * Transcription Validation
       1. Exercises
          * Data Characterization
          * Oversampled Polls
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    6. [Value Imputation](Value_Imputation.ipynb)
       1. Typical-Value Imputation
          * Typical Tabular Data
          * Locality Imputation
       1. Trend Imputation
          * Types of Trends
          * A Larger Coarse Time Series
          * Non-Temporal Trends
       1. Sampling
          * Undersampling
          * Oversampling
       1. Exercises
          * Alternate Trend Imputation
          * Balancing Multiple Features
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    7. [Feature Engineering](Feature_Engineering.ipynb)
       1. Date/time fields
          * Creating Datetimes
          * Imposing Regularity
          * Duplicated Timestamps
       1. String fields
          * Fuzzy Matching
          * Explicit Categories
       1. String Vectors
       1. Decompositions
          * Rotation and Whitening
          * Dimensionality Reduction
          * Visualization
       1. Quantization and Binarization
       1. One-Hot Encoding
       1. Polynomial Features
          * Generating Synthetic Features
          * Feature Selection
       1. Exercises
          * Intermittent Occurrences
          * Characterizing Levels
       1. Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    8. [Closure](Closure.ipynb)
       1. What You Know
       1. What You Don't Know (Yet)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    9. [Glossary](Glossary.ipynb)
    """)


if __name__ == "__main__":
    app.run()
