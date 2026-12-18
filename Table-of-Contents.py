import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Making Data Useful

    ## Preparing Your Data for Analytics, Machine Learning, and Retrieval Augmented Generation in LLMs
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    0. Preface
      1. Doing the Other 80% of the Work
      1. The Double-Edged Advent of AI
      1. Types of Grime
      1. Nomenclature
      1. Typography
      1. Taxonomy
      1. Included Code
      1. Running the Book
      1. Using this Book
      1. Data Hygiene
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    1. Data Ingestion – Tabular Formats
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
        * Apache Parquet
        * SQLite
        * HDF5 and NetCDF-4
      1. Data Frames
        * Polars
         * Pandas
         * Spark/Scala
         * The R Tidyverse
         * Bash for Fun
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    2. Data Ingestion – Hierarchical Formats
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    3. Data Ingestion – Repurposing Data Sources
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    4. Anomaly Detection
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    5. Data Quality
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    6. Value Imputation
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    7. Feature Engineering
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
      1. Summary
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    8. Closure
      1. What You Know
      1. What You Don't Know (Yet)
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    9. Appendix: Ingesting Data into LLMs
      1. Thinking about Reproducibility
      2. How Big Data becomes Small Enough for Context Windows
      3. Lies, Damn Lies, and System Prompts
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <div style="font-family: monospace; white-space: pre;">
    10. Glossary
    </div>
    """)


if __name__ == "__main__":
    app.run()
