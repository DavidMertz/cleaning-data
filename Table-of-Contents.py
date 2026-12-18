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
    <ol>
    <li>Preface
      <ol>
      <li>Doing the Other 80% of the Work</li>
      <li>The Double-Edged Advent of AI</li>
      <li>Types of Grime</li>
      <li>Nomenclature</li>
      <li>Typography</li>
      <li>Taxonomy</li>
      <li>Included Code</li>
      <li>Running the Book</li>
      <li>Using this Book</li>
      <li>Data Hygiene</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Data Ingestion – Tabular Formats
      <ol>
      <li>Tidying Up</li>
      <li>CSV
        <ul>
        <li>Sanity Checks</li>
        <li>The Good, The Bad, and The Textual Data</li>
        </ul>
      </li>
      <li>Spreadsheets Considered Harmful</li>
      <li>SQL RDBMS
        <ul>
        <li>Massaging Data Types</li>
        <li>Repeating in R</li>
        <li>Where SQL Goes Wrong (And How to Notice It)</li>
        </ul>
      </li>
      <li>Other formats
        <ul>
        <li>Apache Parquet</li>
        <li>SQLite</li>
        <li>HDF5 and NetCDF-4</li>
        </ul>
      </li>
      <li>Data Frames
        <ul>
        <li>Polars</li>
        <li>Pandas</li>
        <li>Spark/Scala</li>
        <li>The R Tidyverse</li>
        <li>Bash for Fun</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Data Ingestion – Hierarchical Formats
      <ol>
      <li>JSON
        <ul>
        <li>NaN Handling and Data Types</li>
        <li>JSON Lines</li>
        <li>GeoJSON</li>
        <li>Tidy Geography</li>
        <li>JSON Schema</li>
        </ul>
      </li>
      <li>XML
        <ul>
        <li>User Records</li>
        <li>Keyhole Markup Language</li>
        </ul>
      </li>
      <li>Configuration Files
        <ul>
        <li>INI and Flat Custom Formats</li>
        <li>TOML</li>
        <li>Yet Another Markup Language</li>
        </ul>
      </li>
      <li>NoSQL Databases
        <ul>
        <li>Document-Oriented Databases</li>
        <li>Key/Value Stores</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Data Ingestion – Repurposing Data Sources
      <ol>
      <li>Web Scraping
        <ul>
        <li>HTML Tables</li>
        <li>Non-Tabular Data</li>
        <li>Command-Line Scraping</li>
        </ul>
      </li>
      <li>Portable Document Format</li>
      <li>Image Formats
        <ul>
        <li>Pixel Statistics</li>
        <li>Channel Manipulation</li>
        <li>Metadata</li>
        </ul>
      </li>
      <li>Binary Serialized Data Structures</li>
      <li>Custom Text Formats
        <ul>
        <li>A Structured Log</li>
        <li>Character Encodings</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Anomaly Detection
      <ol>
      <li>Missing data
        <ul>
        <li>SQL</li>
        <li>Hierarchical Formats</li>
        <li>Sentinels</li>
        </ul>
      </li>
      <li>Miscoded Data</li>
      <li>Fixed Bounds</li>
      <li>Outliers
        <ul>
        <li>Z-Score</li>
        <li>Interquartile Range</li>
        </ul>
      </li>
      <li>Multivariate Outliers</li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Data Quality
      <ol>
      <li>Missing Data</li>
      <li>Biasing Trends
        <ul>
        <li>Understanding Bias</li>
        <li>Internally Detectable</li>
        <li>Comparison to Baselines</li>
        </ul>
      </li>
      <li>Benford's Law</li>
      <li>Class Imbalance</li>
      <li>Normalization and Scaling
        <ul>
        <li>Applying a Machine Learning Model</li>
        <li>Scaling Techniques</li>
        <li>Factor and Sample Weighting</li>
        </ul>
      </li>
      <li>Cyclicity and Autocorrelation
        <ul>
        <li>Domain Knowledge Cycles</li>
        <li>Discovered Cycles</li>
        </ul>
      </li>
      <li>Bespoke Validation
        <ul>
        <li>Collation Validation</li>
        <li>Transcription Validation</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Value Imputation
      <ol>
      <li>Typical-Value Imputation
        <ul>
        <li>Typical Tabular Data</li>
        <li>Locality Imputation</li>
        </ul>
      </li>
      <li>Trend Imputation
        <ul>
        <li>Types of Trends</li>
        <li>A Larger Coarse Time Series</li>
        <li>Non-Temporal Trends</li>
        </ul>
      </li>
      <li>Sampling
        <ul>
        <li>Undersampling</li>
        <li>Oversampling</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Feature Engineering
      <ol>
      <li>Date/time fields
        <ul>
        <li>Creating Datetimes</li>
        <li>Imposing Regularity</li>
        <li>Duplicated Timestamps</li>
        </ul>
      </li>
      <li>String fields
        <ul>
        <li>Fuzzy Matching</li>
        <li>Explicit Categories</li>
        </ul>
      </li>
      <li>String Vectors</li>
      <li>Decompositions
        <ul>
        <li>Rotation and Whitening</li>
        <li>Dimensionality Reduction</li>
        <li>Visualization</li>
        </ul>
      </li>
      <li>Quantization and Binarization</li>
      <li>One-Hot Encoding</li>
      <li>Polynomial Features
        <ul>
        <li>Generating Synthetic Features</li>
        <li>Feature Selection</li>
        </ul>
      </li>
      <li>Summary</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Closure
      <ol>
      <li>What You Know</li>
      <li>What You Don't Know (Yet)</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Appendix: Ingesting Data into LLMs
      <ol>
      <li>Thinking about Reproducibility</li>
      <li>How Big Data becomes Small Enough for Context Windows</li>
      <li>Lies, Damn Lies, and System Prompts</li>
      </ol>
    </li>
    </ol>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(r"""
    <ol>
    <li>Glossary</li>
    </ol>
    """)


if __name__ == "__main__":
    app.run()
