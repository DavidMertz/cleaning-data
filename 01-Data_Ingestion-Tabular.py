import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Data Ingestion – Tabular Formats

    Much, perhaps most, of the data in the world both does and should live in tabular formats. Data is often best expressed as rows and columns.  It is possible to represent *every* collection of *structured data* in terms of multiple "flat" or "tabular" collections if we have a concept of *foreign keys*.  Relational database management systems (RDBMS) have had a great deal of success since 1970, and a very large part of all the world's data lives in RDBMS's.  Another large share lives in formats that are not relational as such, but that are nonetheless tabular, wherein relationships may be *imputed* in an ad hoc, but uncumbersome, way.

    The data ingestion chapters will concern themselves chiefly with structural or mechanical problems that make data dirty.  Later in the book we will focus more on content or numerical issues in data.

    This chapter discusses tabular formats including CSV, spreadsheets, SQL databases, and scientific array storage formats.  The last sections look at some general concepts around data frames, which will typically be how data scientists manipulate tabular data. Much of this chapter is concerned with the actual mechanics of ingesting and working with a variety of data formats, using several different tools and programming languages. The Preface discusses why I wish to remain language agnostic—or multilingual—in my choices.  Where each format is prone to particular kinds of data integrity problems, special attention is drawn to that.  Actually *remediating* those characteristic problems is largely left until later chapters; detecting them is the focus of our attention here.

    We run the setup code that will be standard throughout this book.  As the Preface mentions, each chapter can be run in full, assuming available configuration files have been utilized.
    """)


@app.cell
def _():
    import duckdb
    import pandas as pd
    import polars as pl

    from src.setup import R, bash, print_err

    import marimo as mo

    return R, bash, duckdb, mo, pd, pl, print_err


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With our Python libraries (and R function) available, we can utilize them to start cleaning data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Tidying Up

    Hadley Wickham and Garrett Grolemund, in their excellent and freely available book, <u>[R for Data Science](https://r4ds.had.co.nz/)</u>, promote the concept of "tidy data." The Tidyverse collection of R packages attempt to realize this concept in concrete libraries.  Wickham and Grolemund's idea of tidy data has a very close intellectual forebearer in the concept of database normalization, which is a large topic addressed in depth neither by them nor in this current book.  The canonical reference on database normalization is C. J. Date's <u>An Introduction to Database Systems</u> (Addison Wesley; 1975 and numerous subsequent editions).

    In brief, tidy data carefully separates variables (the columns of a table; also called features or fields) from observations (the rows of a table; also called samples).  At the intersection of these two, we find values, one data item (datum) in each cell.  Unfortunately, the data we encounter is often not arranged in this useful way, and it requires *normalization*.  In particular, what are really values are often represented either as columns or as rows instead. To demonstrate what this means, let us consider an example.

    Returning to the small elementary school class we presented in the Preface, we might encounter data looking like the following. DuckDB is one of numerous tools we might use to read CSV files.
    """)


@app.cell
def _(duckdb):
    students = duckdb.read_csv("data/students-scores.csv")
    print(duckdb.sql("SELECT * FROM students"), end="")
    return (students,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This view of the data is easy for humans to read.  We can see trends in the scores each student received over several years of education by reading rows.  Moreover, this format might lend itself to useful visualizations fairly easily.

    This next cell uses a "fluent" programming style that may be unfamiliar to some Python programmers.  I discuss this style in the section below on data frames.  The fluent style is used in many data science tools and languages. For example, this is typical Pandas code that plots the students' scores by year.
    """)


@app.cell
def _(students):
    # We map the letter grade strings into numbers
    to_num = {
        "A+": 4.3, "A": 4, "A-": 3.7,
        "B+": 3.3, "B": 3, "B-": 2.7,
        "C+": 2.3, "C": 2, "C-": 1.7,
    }
    (
        students.to_df()  # A Pandas DataFrame for dataviz
        .map(lambda cell: to_num.get(cell, cell))
        .set_index("Last Name")
        .drop("First Name", axis=1)
        .T.plot(title="Student score by year", figsize=(8, 4))
        .legend(bbox_to_anchor=(1, 0.75))
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Problems with Untidy Data

    Our data layout exposes its limitations once the class advances to 7th grade, or if we were to obtain 3rd grade information.  To accommodate such additional data, we would need to change the number and position of columns, not simply add additional rows.  It is natural to make new observations or identify new samples (rows), but is usually awkward to change the underlying variables (columns).

    The particular class level (e.g. 4th grade) that a letter grade pertains to is, at heart, a value not a variable.  Another way to think of this is in terms of independent variables versus dependent variables.  Or in machine learning terms, features versus target.  In some way, the class level might correlate with or influence the resulting letter grade; perhaps the teachers at the different levels have different biases, or children of a certain age lose or gain interest in schoolwork, for example.

    For most analytic purposes, this data would be more useful if we make it tidy (normalized) before further processing.  In Pandas, we can use the `DataFrame.melt()` method to perform this tidying. In Polars we can use `DataFrame.unpivot()`. In the R Tidyverse, the `tidyr` package has the similar `pivot_longer()`.

    You can read about these APIs (or ask IDEs and AI tools to help), but the key thing is that we preserves data while simply moving it between column labels and data values.

    For the below example, let's show the tidying operation in R, using the `tidyverse` (specifically `tidyr`).  Other tools perform an equivalent transformation. A tibble is a kind of data frame that is preferred in the Tidyverse.
    """)


@app.cell
def _(R, students):
    tidy_students = R(
        """
        library("tidyr")
        result <- students %>%
          # Column names are munged slightly by R
          pivot_longer(c('Grade.4', 'Grade.5', 'Grade.6'),
            names_to = "Level",
            values_to = "Score")
        result        
        """,
        out="result",
        students=students
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The simple example above gives you a first feel for tidying tabular data.  To reverse the tidying operation that moves variables (columns) to values (rows), the `pivot_wider()` function in `tidyr` can be used.  In Pandas there are several related methods on DataFrames, including `.pivot()`, `.pivot_table()`, and `.groupby()` combined with `.unstack()`, which can create columns from rows. In Polars, use `.pivot()`.

    Having looked at the idea of tidyness as a general goal for tabular, let us begin looking at specific data formats, beginning with comma-separated values and fixed-width files.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## CSV

    Delimited text files, especially comma-separated values (CSV) files, are ubiquitous.  These are text files that put multiple values on each line, and separate those values with some semi-reserved character, such as a comma.  They are almost always the exchange format used to transport data between other tabular representations, but a great deal of data both starts and ends life as CSV, perhaps never passing through other formats.

    Reading delimited files is not the fastest way of reading data from disk into RAM memory, but it is also not the slowest.  Of course, that concern only matters for large-ish data sets, not for the small data sets that make up most of our work as data scientists (small, nowadays, means roughly "fewer then 250k rows").

    There are a great number of deficits in CSV files, but also some notable strengths.  CSV files are the format second most susceptible to structural problems.  All formats are generally equally prone to content problems, which are not tied to the format itself.  Spreadsheets like Excel are, of course, *by a very large margin* the worst format for every kind of data integrity concern.

    At the same time, delimited formats—or fixed-width text formats—are also almost the only ones you can easily open and make sense of in a text editor or easily manipulate using command-line tools for text processing.  Thereby delimited files are pretty much the only ones you can fix fully manually without specialized readers and libraries.  Of course, formats that rigorously enforce structural constraints *do avoid some* of the need to do this.  Later in this chapter, and in the next two chapters, a number of formats that enforce structure more rigorously are discussed.

    One issue that you could encounter in reading CSV or other textual files is the actual character set encoding may not be the one you expect, or that is the default on your current system.  In this age of Unicode, this concern is diminishing, but only slowly, and archival files continue to exist.  This topic is discussed in chapter 3 (*Data Ingestion – Repurposing Data Sources*) in the section *Custom Text Formats*.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Sanity Checks

    As a quick example, suppose you have just received a medium sized CSV file (100k lines), and you want to make a quick sanity check on it. At this stage, we are concerned about whether the file is formatted correctly at all.  We can do this with command-line tools, even if most libraries are likely to choke on them (such as shown in the next code cell).  Of course, we could also use Python, R, or another general-purpose language if we just consider the lines as text initially.
    """)


@app.cell
def _(pd, print_err):
    try:
        pd.read_csv("data/big-random.csv")
    except Exception as err:
        print_err(err)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    What went wrong there? Let us check.

    There is some sort of problem on line 75 according to Pandas (and perhaps on other lines as well).  For one-off analyses, I often find a Bash command pipe to be the easiest approach; being familiar with command-line tools is a great benefit to data scientists. However, we absolutely could perform this same analysis in Python, R, or other languages.
    """)


@app.cell
def _(bash):
    bash("""
      cat data/big-random.csv |
      tr -d -c ',\n' |
      awk '{ print length; }' |
      sort |
      uniq -c
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It seems that 99,909 of the lines have the expected 5 commas.  But 46 have a deficit and 45 a surplus.  Perhaps we will simply discard the bad lines, but that is not altogether too many to consider fixing by hand, even in a text editor.  We need to make a judgement, on a per problem basis, about both the relative effort and reliability of automatic versus manual approaches.  Let us take a look at a few of the problem rows.
    """)


@app.cell
def _(bash):
    bash(""" 
      grep -C1 -nP '^([^,]+,){7,}' data/big-random.csv | head
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Looking at these lists of Italian words and integers, with slightly varying number of fields does not immediately illuminate the nature of the problem.  We likely need more domain or problem knowledge.  However, given that fewer than 1% of rows are a problem, perhaps we should simply discard them for now.  If you do decide to make a modification such as removing rows, then versioning the data, with accompanying documentation of change history and reasons, becomes crucial to good data and process provenance.

    This next cell uses a regular expression to filter the lines in the "almost CSV" file.  The pattern may appear confusing, but regular expressions provide a compact way of describing patterns in text.  The match in `pat` indicates that from beginning of a line (`^`) until the end of that line (`$`) there are exactly five repetitions of character sequences that do not include commas, each followed by one comma (`[^,]+,`).
    """)


@app.cell
def _(pd):
    import re
    pat = re.compile(r'^([^,]+,){5}[^,]*$')
    with open('data/big-random.csv') as fh:
        lines = [l.strip().split(',')
            for l in fh if re.match(pat, l)]
    print(pd.DataFrame(lines))


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We used Bash to diagnose, and pure-Python to remediate, the formatting issue encountered.  In this case, we could have used Pandas or Polars directly:

    ```python
    pd.read_csv(..., on_bad_lines="skip")
    pl.read_csv(..., truncate_ragged_lines=True)
    ```
    However, these switches only work when we know the nature of the file corruption.  It is useful to drop to a lower level to *understand* the underlying cause(s) first.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### The Good, The Bad, and The Textual Data

    Let us return to some virtues and deficits of CSV files.  Here when we mention CSV, we really mean any kind of delimited file.  And specifically, text files that store tabular data, nearly always use a single character for a delimiter, and end rows/records with a newline (or carriage return and newline in legacy formats).  Other than commas, probably the most common delimiters you will encounter are tabs and the pipe character `|`.  However, nearly all tools are more than happy to use an arbitrary character.

    Fixed-width files are similar to delimited ones.  Technically they are different in that, although they are line oriented, they put each field of data in specific character positions within each line. An fixed-width example is shown below.  Decades ago, when Fortran and Cobol were more popular, fixed-width formats were more prevalent; their use has diminished in favor of delimited files.  In any case, fixed-width textual data files have most of the same pitfalls and strengths as do delimited ones.

    The combination of delimited and fixed-width files is often called, collectively, "flat files."
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### The Bad

    **Data Types**

    Columns in delimited or flat files do not carry a data type, being simply text values. Many tools will (optionally) make guesses about the data type, but these are subject to pitfalls. Moreover, even where the tools accurately guess the broad type category (i.e. string vs. integer vs. real number), they cannot guess the specific bit length desired, where that matters.

    Likewise, the representation used for “real” numbers is not encoded in flat files. Most systems cast values to IEEE-754 floating-point numbers of some length, but sometimes decimals of some specific length are more appropriate for a purpose.

    The most typical way that type inference goes wrong is where the initial records in some dataset have an apparent pattern, but later records deviate from this. The software library may infer one data type but later encounter strings that cannot be cast as such.

    For example, you might get data about commercial products that have a “part number.” As I've found in concrete jobs, that number might be
    an integer for months, but then start to have a different format (or mix formats). Downstream tooling will often have hard-coded a wrong assumption about the undocumented data type. Defining SQL schemas is a common example, but it can be other code as well.

    Let's look at a sample file and illustrate this issue, albeit in a slightly forced manner for this simplification.
    """)


@app.cell
def _(bash):
    bash("""
      cat data/parts.fwf
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Suppose we only read the first three rows and allowed Pandas (or another data frame library) to infer types.
    """)


@app.cell
def _(pd):
    print(pd.read_fwf("data/parts.fwf", nrows=3).dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Here we guess the `int64` data type of `Part_No`.  In contrast, if we read more data (within the same file, or from new files), we can reach a different conclusion. Here `Part_No` becomes a string column.
    """)


@app.cell
def _(pd):
    print(pd.read_fwf("data/parts.fwf").dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    R tibbles behave similarly to Pandas.  Tibbles always use 1000 rows for imputation while Pandas reads a dynamically determined number, but still only tens of thousands.
    """)


@app.cell
def _(R):
    R("""
      library("tidyverse")
      read_table("data/parts.tsv", n_max=3)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Again, the first three rows are consistent with an numeric data type, although this is inaccurate for later rows. This version of R decided to use the `<dbl>` type rather than `<int>`, but the point is it didn't choose `<chr>`.
    """)


@app.cell
def _(R):
    R("""
      library("tidyverse")
      read_table("data/parts.tsv")
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Character Escaping**

    Delimited files—but not so much fixed-width files—are prone to escaping issues.  In particular, CSVs often contain fields that can contain commas within the value itself.  When done right, this comma should be escaped.  It is often done wrong in practice.

    CSV is actually a family of different dialects, mostly varying in their escaping conventions.  As well as escaping, spacing before or after commas is treated differently across dialects. One approach to escaping is to put quotes around either every string value, or every value of any kind, or perhaps only those values that contain the prohibited comma.  This varies by tool and by the version of the tool.  Of course, if you quote fields, there is potentially a need to escape those quotes; usually this is done by placing a backslash before the quote character when it is part of the value.

    An alternate approach is to place a backslash before those commas that are not intended as a delimeter but rather as part of a string value (or numeric value that might be formatted, e.g. `$1,234.56`). Guessing the variant can be a mess, and even single files are not necessarily self consistent between rows (often different tools or versions of tools have touched the data).

    Tab-separated and pipe-separated formats are often chosen with the hope of avoiding escaping issues.  This works to an extent.  Both tabs and pipe symbols are far less common in ordinary string values. But both still wind up occurring in text occasionally, and all the escaping issues come back.  Moreover, in the face of escaping, the simplest tools sometimes fail.  For example, the Bash command `cut -d,` will not work in these cases, nor will Python's `str.split(',')`.  A more custom parser becomes necessary, albeit a simple one compared to full-fledged grammars.  Python's standard library `csv` module is one such custom parser.

    The corresponding danger for fixed-width files, in contrast to delimited ones, is that values become too long.  Within a column range you can have any characters whatsoever (other than newlines).  But once the description or name that someone thought would never be longer than, say, 20 characters becomes 21 characters, the format fails.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Datetime Formats**

    A special consideration arises around reading datetime formats.  Data frame libraries that read datetime values typically have an optional switch to parse certain columns as a datetime format.  Libraries such as Polars and Pandas will make heuristic guesses of datetime formats based on the first handful of rows in a flat file.  This works if date formats are consistent across all the rows of a file; such a hope is frequently violated in real-world data.

    Pandas has a function `pd.to_datetime(..., format="mixed")` that will make guesses about each individual cell value, but it is *vastly slower* than when we can assume the same format for every value in a column.

    For this problem of parsing heterogeneous dates in Python, I created the library `gnosis-date-parser` (https://pypi.org/project/gnosis-date-parser/) that performs much better than previous solutions (50x faster than Pandas, 10,000x faster than pure-Python solutions).  You can install it with:

    ```
    pip install gnosis-date-parser[polars]
    ```

    Let's work with the same "parts" data we saw above.
    """)


@app.cell
def _(pl):
    parts = pl.read_csv("data/parts.tsv", separator="\t")
    print(parts)
    return (parts,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The data frame looks good, but we'd like those datetime values to have a relevant data type and values. The speed of `gnosis-date-parser` is irrelevant for these four rows, but it becomes important when you are working with hundreds of thousands, or millions, of rows.
    """)


@app.cell
def _(parts):
    from date_parser import parse_series
    print(
        parts.with_columns(Date=parse_series(parts["Date"]))
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We have looked at some challenges and limitations of delimited and fixed-width formats, let us consider their considerable advantages as well.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### The Good

    The biggest strength of CSV files, and their delimited or fixed-width cousins, is the ubiquity of tools to read and write them.  Every library dealing with data frames or arrays, across every programming language, knows how to handle them.  Most of the time the libraries parse the quirky cases pretty well.  Every spreadsheet program imports and exports as CSV.  Every RDBMS—and most non-relational databases as well—imports and exports as CSV.  Most programmers' text editors even have facilities to make editing CSV easier.  Python has a standard library module `csv` that processes many dialects of CSV (or other delimited formats) as a line-by-line record reader.

    The fact that so very many structurally flawed CSV files live in the wild shows that not *every* tool handles them entirely correctly.  In part, that is probably because the format is simple enough to *almost* work without custom tools at all. I have myself, in a "throw-away script," written `print(",".join([a,b,c,d]), file=csv)` countless times; that works well, until it doesn't.  Of course, throw-away scripts become fixed standard procedures for data flow far too often.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Flexible Typing**

    The lack of type specification can be a strength rather than a weakness.  For example, the part numbers discussed above may have started out always being integers as an actual business rule but later on a need arose to use non-integer "numbers."  With formats that have a formal type specifier, we generally have to perform a migration and data copy to move old data into a new format, with its loosened or revised constraints.

    One particular case where a data type change happens especially often, in my experience, is with finite-width character fields.  Initially some field is specified as needing 5, or 15, or 100 characters for its maximum length, but then a need for a longer string is encountered later, and a fixed table structure or SQL database needs to be modified to accommodate the longer length.  Even more often—especially with databases—the requirement is underdocumented, and we wind up with a data set filled with truncated strings that are of little utility (and perhaps permanently lost data).

    Text formats in general are usually flexible in this regard. Delimited files—but not fixed-width files—will happily contain fields of arbitrary length.  This is similarly true of data files formatted as JSON, YAML, TOML, XML, as log files, or using other textual formats (often with line-oriented records).<sup><i>config</i></sup>  In most of these, data typing is loose and only genuinely exists in the data processing steps.  Such is often a great virtue.

    <div id="config" class="footnote">
    <span class="footnote-label">config</span>
    YAML usually contains relatively short configuration information rather than *data* in the prototypic sense.  TOML is a similar format in this regard, as is the older INI format.  All of these are really intended for hand editing, and hence are usually of small size, even though good APIs for reading and writing their data are common.  While you <i>could</i> put a million records into any of these formats, you will rarely or never encounter that in practice.
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Aggregation**

    A related "looseness" of CSV and similar formats is that we often indefinitely aggregate multiple CSV files that follow the same informal schema.  Writing a different CSV file for each day, or each hour, or each month, of some ongoing data collection is very commonplace.  Many tools will seamlessly treat collections of CSV files (matching a *glob* pattern on the file system) as a single data set.  Even for tools that do not directly support this, manual concatenation is not difficult.  But under the model of having a directory that contains an indefinite number of related CSV snapshots, presenting it as a single common object is helpful.

    The libraries that handle families of CSV files seamlessly are generally lazy, and sometimes distributed.  That is, with these tools, you do not typically read in all the CSV files at once, or at least not into the main memory of a single machine.  Rather, various cores or various nodes in a cluster will each obtain file handles to individual files, and the schema information will be inferred from only one or a few of the files, with actual processing deferred until a specific (parallel) computation is launched.  Splitting processing of an individual CSV file across cores is not easily tractable since a reader can only determine where a new record begins by scanning until it finds a newline.

    As an example, we have a number of files nested under our `data/multicsv/` directory, each named after a day, such as `2000-01-01.csv` and `2000-01-19.csv`. Importantly, the content of each has the same format, e.g.
    """)


@app.cell
def _(bash):
    bash(""" 
      head -4 data/multicsv/2000-01-27.csv
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can imagine this is some sort of recurring log format.  In particular, each of the files has a timestamp for each second, making for 86,400 records per file.  Even in full, this collection isn't _big data_ by any contemporary standards, but it lets us show a pattern.

    <u>Polars</u>

    Using a library such as Polars, we can lazily read the entire collection, and then efficiently perform operations on the data as one virtual object.
    """)


@app.cell
def _(pl):
    # Only create a LazyFrame
    multi_df = pl.scan_csv("data/multicsv/*.csv")
    print(multi_df)
    return (multi_df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Operations on this aggregated object need not touch all of the underlying files. In this case we work with five of the 30 total files. The estimated rows Polars arrived at is considerably less than the 2,592,000 rows in the actual collection; but a `LazyFrame` is a recipe not a concrete collection.
    """)


@app.cell
def _(multi_df, pl):
    from datetime import datetime

    summary_pl = (
        multi_df.select(
            date=pl.col("timestamp").str.to_datetime(
                "%Y-%m-%d %H:%M:%S").dt.date(),
            x=pl.col("x").cast(pl.Float32),
            y=pl.col("y").cast(pl.Float32),
        )
        .filter(pl.col("date") < datetime(2000, 1, 7))
        .group_by("date")
        .agg(
            x_day_avg=pl.col("x").mean(),
            y_day_avg=pl.col("y").mean(),
        )
        .sort("date")
        .collect()
    )
    print(summary_pl)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <u>DuckDB</u>

    Let's look at the equivalent code in a different library. We can use the Python binding to DuckDB as an example. Very similar code would occur in another wrapping language to DuckDB, or in its command-line interface.
    """)


@app.cell
def _(duckdb):
    summary_ddb = duckdb.sql("""
        SELECT
            timestamp::DATE AS date,
            round(mean(x), 6) AS x_day_avg,
            round(mean(y),6) AS y_day_avg
        FROM read_csv("data/multicsv/*.csv")
        WHERE timestamp::TIMESTAMP < '2000-01-07'
        GROUP BY date
        ORDER BY date
        """)
    print(summary_ddb)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    SQL can certainly be a compact way to express operations like this. A bit more is needed for the Polars version, but the structure of operations is similar.

    Under a deferred computation approach, the operation can skip most of the work if we had thousands of CSV files rather than just 30 (assuming we filtered just as narrowly). In particular, we would not perform billions of date and float conversions, but only the few thousand required for the operations.<sup>efficiency</sup>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r'''
    <div id="computation" class="footnote">
    <span class="footnote-label">efficiency</span>
    While libraries like DuckDB and Polars can avoid a lot of unecessary computation <i>automatically</i>, we can also do better still with planning.  For example, even though our examples avoided parsing many numeric values, they still had to determine, for every timestamp, whether it did or did not meet our predicate.

    Within a family of CSV files, we can use "hive partitioning" to divide the data according to an index-like distinction. For example, if we were to name the files in this collection like:

    ```
    data/multicsv/date=2000-01-01/records.csv
    data/multicsv/date=2000-01-02/records.csv
    ...
    ```

    Then DuckDB by default, and Polars with the `hive_partitioning=True` parameter, will work out that different files contain only particular dates.

    In Parquet format, most of that work is done for us by the format itself.  While a Parquet file is not a database with a full index, it <i>does</i> contain the upper and lower bounds of each column, which suffices in skipping files for the analysis shown.  If we had a family of Parquet files instead, we'd simply write:

    ```python
    # In Polars
    pqp = pl.scan_parquet("path/to/*.parq")
    # In DuckDB
    pqd = duckdb.sql("""
        SELECT ...
        FROM read_parquet("path/to/*.parq")
        ...
    """)
    ```
    </div>
    ''')


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Having looked at some pros and cons of working with CSV data, let us turn to another format where a great deal of data is stored.  Unfortunately, for spreadsheets, there are almost exclusively cons.

    ## Spreadsheets Considered Harmful

    Spreadsheets in general, and Excel in particular, are anathema to effective data science.  While perhaps not as much as in CSV files, a great share of the world's data lives in Excel spreadsheets.  There are numerous kinds of data corruption that are the special realm of spreadsheets.  As well, data science tools read spreadsheets much more slowly than they do every other format, while spreadsheets also have hard limits on the amount of data they can contain that other formats do not impose.

    Most of what spreadsheets do to make themselves convenient for their users makes them bad for scientfic reproducibility, data science, statistics, data analysis, and related areas.<sup><i>computation</i></sup> Spreadsheets have apparent rows and columns in them, but nothing enforces consistent use of those, even within a single sheet.  

    Some particular feature often lives in column F for some rows, but the equivalent thing is in column H for other rows, for example.  Contrast this with a CSV file or an SQL table; for these latter formats, while all the data in a column is not necessarily *good* data, it generally must pertain to the same feature.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div id="computation" class="footnote">
    <span class="footnote-label">computation</span>
    One danger of spreadsheets is does not concern data ingestion, per se. Computation within spreadsheets is spread among many cells in no easily inspectable order. This has led to numerous large-scale disasterous consequences (loss of <a href="https://www.businessinsider.com/excel-partly-to-blame-for-trading-loss-2013-2">billions in financial transaction</a>; a <a href="https://theconversation.com/the-reinhart-rogoff-error-or-how-not-to-excel-at-economics-13646">worldwide economic planning debacle</a>; a <a href="https://www.bbc.com/news/technology-54423988">massive failure of Covid-19 contact tracing</a> in the UK).  

    The <a href="http://www.eusprig.org/">European Spreadsheet Risks Interest Group</a> is an entire organization devoted to chronicling such errors.  They present a number of lovely quotes, including this one:

    <blockquote>There is a literature on denial, which focuses on illness and the fact that many people with terminal illnesses deny the seriousness of their condition or the need to take action. Apparently, what is very difficult and unpleasant to do is difficult to contemplate. Although denial has only been studied extensively in the medical literature, it is likely to appear whenever required actions are difficult or onerous. Given the effortful nature of spreadsheet testing, developers may be victims of denial, which may manifest itself in the form of overconfidence in accuracy so that extensive testing will not be needed. –<a href="http://arxiv.org/abs/0804.0941">Ray Panko, 2003</a>
    </blockquote>

    In procedural programming (including object-oriented programming), actions flow sequentially through code, with clear locations for branches or function calls; even in functional paradigms, compositions are explicitly stated.  In spreadsheets it is "anyone's guess" what computation depends on what else, and what data ranges are actually included.  Errors can occasionally be found accidentally, but program analysis and debugging are nearly impossible.  Users who know only, or mostly, spreadsheets will likely object that some tools exist to identify dependencies within a spreadsheet; this is technically true in the same sense as that many goods transported by freight train could also be carried on a wheelbarrow.
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Hidden and Heuristic Data Types

    Every cell in a spreadsheet can have a different data type.  Usually the type is assigned by heuristic guesses within the spreadsheet interface.  These are highly sensitive to the exact keystrokes used, the order cells are entered, whether data is copy/pasted between blocks, and numerous other things that are both hard to predict and that change between every version of every spreadsheet software program.

    Infamously, for example, Excel interprets the gene name 'SEPT2' (Septin 2) as a date (at least in a wide range of versions).  Compounding the problem, the interfaces of spreadsheets make determining the data type for a given cell uncomfortably difficult.

    Let us start with an example.  The screenshot below is of a commonplace and ordinary looking spreadsheet.  Yes, some values are not aligned in their cells exactly consistently, but that is purely an aesthetic issue.  The first problem that jumps out at us is the fact that one sheet is being used to represent two different (in this case related) tables of data.  Already this is going to be difficult to make tidy.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.image("img/Excel-Pitfalls.png", alt="Excel Pitfalls", width="80%", caption="Excel Pitfalls")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If we simply tell our favorite data frame library to try to make sense of this file, it will make a sincere effort to apply fairly intelligent heuristics.  Pandas tries much harder than does Polars to guess what data intends; this can obviously be either good or bad. Let us look at some examples.
    """)


@app.cell
def _(pd):
    xlsx_pd = pd.read_excel("data/Excel-Pitfalls.xlsx")
    print(xlsx_pd)
    print("-"*50)
    print(xlsx_pd.dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This cannot be an entirely useful read because we have effectively read two unrelated (sub)tables into one data frame.  But we can already notice a surprising value for `id` of 1019.5.  In the spreadsheet itself we only saw integer values because the display in those tools is often configured to hide details about the actual data.  Whether that column is intended as a floating-point or an integer is not obvious from the data alone.

    In the more strict Polars, reading the same problematic spreadsheet treats all the data as string data type since it cannot find a different definitive answer.  This won't be *wrong* as such, but we will need additional steps to apply specific data types per column.
    """)


@app.cell
def _(pl):
    xlsx_pl = pl.read_excel("data/Excel-Pitfalls.xlsx")
    print(xlsx_pl)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Regions with Varying Meanings

    Let's try some manual intervention to pull out the two separate tables we actually care about. By eyeballing the data, we can determin that the first 5 rows contain the first table of interest (including the header on the first row). Here we keep the exact underlying data types contained in the Excel sheet itself.
    """)


@app.cell
def _(pd):
    xlsx_5rows = pd.read_excel(
        "data/Excel-Pitfalls.xlsx",
        nrows=4,
        dtype=object,
    )
    print(xlsx_5rows)
    print("-" * 50)
    print(xlsx_5rows.dtypes)
    return (xlsx_5rows,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can read in the bottom table in a similar manner, although we allow Pandas do perform type inference in this case.
    """)


@app.cell
def _(pd):
    xlsx_7plus = pd.read_excel(
        "data/Excel-Pitfalls.xlsx",
        skiprows=7,
        engine="openpyxl",
    )
    print(xlsx_7plus)
    print("-" * 50)
    print(xlsx_7plus.dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In its looseness, Pandas often casts many values to the *object* data type that can hold many different kinds of underlying Python objects. The `id` and `timestamp` columns are examples of this when we look at what was intrinsic to the spreadsheet.
    """)


@app.cell
def _(xlsx_5rows):
    print("timestamp")
    for cell in xlsx_5rows["timestamp"]:
        print(f"{str(cell):>22} {type(cell)}")
    print("\nid")    
    for cell in xlsx_5rows["id"]:
        print(f"{str(cell):>10} {type(cell)}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    One "timestamp" is not an actual timestamp, but simply a string that looks like one. Likewise, the "id"s that looked like integers are a mixture of ints, floats, and strings.  

    In this particular small example we can parse that string with Pandas.  Real-life spreadsheets often provide values that are much more ambiguous and often impossible to parse as dates.  Look above at the screenshot of a spreadsheet to notice that the data type is invisible in the spreadsheet itself.

    The Pandas `to_datetime()` function is idempotent<sup>idempotent</sup> and we can use it to clean up.  However, many spreadsheets are far messier, and the conversion will simply not succeed, producing an `object` column in any case.  Particular cells in a column might contain numbers, formulae, or strings looking nothing like dates (or sometimes strings looking just enough like date string that a human, but not a machine, might guess the intent; say 'Decc 23,, 201.9').
    """)


@app.cell
def _(pd, xlsx_5rows):
    fixed = xlsx_5rows.assign(
        timestamp=lambda df:  pd.to_datetime(df["timestamp"]))
    print(fixed)
    print("-" * 50)
    print(fixed.dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div id="idempotent" class="footnote">
    <span class="footnote-label">idempotent</span>
    The word and concept idempotent is a useful one in mathematics, computer science, and programming in general. It means that calling the same function again on its own output will continue to produce the same answer.

    In ordinary programming terms, this means that you do not have to worry as much about potentially modifying a value repeatedly in an idempotent way. Whatever the initial x is, you know that:

    ```
    pd.to_datetime(x) == pd.to_datetime(pd.to_datetime(x))
    ```
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Other columns pose a similar difficulty.  The values that look identical in the spreadsheet view of the `id` column are actually a mixture of integers, floating-point numbers, and strings.  It is *conceivable* that such was the intention, but in practice it is almost always an accidental result of the ways that spreadsheets hide information from their users.  

    By the time these data sets arrive on your data science desk, they are merely messy, and the causes are lost in the sands of time.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Fragile Human Workflows

    Of course data frame tools can type cast values subsequent to reading them, but we require domain-specific knowledge of the data set to know what casts are appropriate. Below is a very simple example; in practice you are likely to deal with hundreds of columns with varying properties.
    """)


@app.cell
def _(pd, xlsx_5rows):
    # Cast based on domain and problem knowledge
    print(
        xlsx_5rows.astype(
            {"id": "uint16", "name": "string", "x": float}
        )
        .assign(timestamp=lambda df:
                pd.to_datetime(df["timestamp"]))
        .dtypes
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    What makes spreadsheets harmful is not principally their underlying data formats.  Non-ancient versions of Excel (`.xlsx`), LibreOffice (OpenDocument, `.ods`), and Gnumeric (`.gnm`) have all adopted a similar format at the byte level.  That is, they all store their data in XML formats, then compress those to save space.  As I mentioned, this is slower than other approaches, but that concern is secondary.

    If one of these spreadsheet formats were used purely as an exchange format among structured tools, they would be perfectly suitable to preserve and represent data.  It is instead the social and user interface (UI) elements of spreadsheets that make them dangerous.  The "tabular" format of Excel combines the worst elements of untyped CSV and strongly typed SQL databases.  Rather than assign a data type by column/feature, it allows type assignments per cell.

    Per-cell typing is almost always the wrong thing to do for any data science purpose.  It neither allows flexible decisions by programming tools (either using inference or type declaration APIs) nor does it enforce consistency of different values that should belong to the same feature at the time data is stored.  Moreover, the relatively free-form style of entry in the user interfaces of spreadsheets does nothing to guide users away from numerous kinds of entry errors (not only data typing, but also various misalignments within the grid, accidental deletions or insertions, and so on).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Using AI Assistants

    Many users will create messy spreadsheets that you will need to extract data from. Happily, this is also a case where AI coding assistants (agents) will often do a remarkably good job at cleanup of the kind this section has discussed.

    For example, I currently run the model qwen4:35b-a3b on a local machine, using Claude Code 2.1.358 as a CLI harness.  By the time you read this, other models and other CLI tools and/or code editors will be current, and these specific versions will feel out-of-date.  I asked my AI assistant a fairly simple question:

    > Let's do an exercise independent of the notebook we've been working on. If we simply received Excel-Pitfalls.xlsx "in the wild", what could you do to clean it up for use in data science workflows?

    I suspect that, notwithstanding my instruction, the model took some advantage of the context of this chapter. Nonetheless, with only that instruction, it was able to produce the script `clean_excel_pitfalls.py` (included in the repository for this book).  The generated code is verbose—as AI code tends to be—but generally clean and easy to follow. This initial script presumably will not generalize fully to other inputs, but it is relatively flexible as a starting point.

    The docstring of the generated script is informative:

    ```
    Clean a messy "in the wild" spreadsheet for
    data science use.

    Implements the workflow analyzed for
    data/Excel-Pitfalls.xlsx:

      1. inspect   — read the raw cell grid (values
                     *and* stored Python types) with
                     openpyxl, before any "smart"
                     reader guesses at structure or
                     types;
      2. segment   — find the implicit tables: blocks
                     of consecutive non-empty rows
                     whose first all-string row is a
                     header; whitespace-only rows are
                     separators, not data (and are
                     reported as anomalies);
      3. extract   — build one object-dtype DataFrame
                     per table, using the original
                     sheet row numbers as the index so
                     anomalies can cite exact cell
                     coordinates;
      4. repair    — per column: parse timestamps with
                     pd.to_datetime, convert
                     numeric-looking strings with
                     pd.to_numeric, strip stray
                     whitespace from text; every
                     conversion or judgment is logged
                     as an anomaly record;
      5. reconcile — if the tables share key columns
                     and have disjoint value columns,
                     outer-merge them; rows with no
                     counterpart in another table are
                     reported;
      6. persist   — write the cleaned tables, the
                     merged table, and the anomaly
                     report as CSV.  The source
                     workbook is never modified; this
                     script (under version control)
                     is the record of every decision.
    ```

    Running the script against our problem child of this section produces four outputs.

    1. data/Excel-Pitfalls-anomalies.csv
    2. data/Excel-Pitfalls-clean-table1.csv
    3. data/Excel-Pitfalls-clean-table2.csv
    4. data/Excel-Pitfalls-merged.csv

    The most interesting of these are the documentation of anomalies and the merged records.
    """)


@app.cell
def _(pl):
    print(
        pl.read_csv(
            "data/Excel-Pitfalls-merged.csv"
        ).with_columns(
            timestamp=pl.col("timestamp").str.to_datetime()
        )
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The data types identified are good (but a manual step to get the datetime). More interestingly, the AI generated code correctly identified the implicit joinability of the to implicit sub-tables in the spreadsheet. The identification of anomalies is even more interesting.
    """)


@app.cell
def _(pl):
    print(
        pl.read_csv(
            "data/Excel-Pitfalls-anomalies.csv"
        ).select(
            ["coordinate", "action"]
        )
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Additional anomaly diagnosis is in the columns `table`, `sheet_row`, `issue`, `detail` and `column`. Showing the `action` gives the best sense of the tool's analysis.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## SQL RDBMS

    Relational databases management systems (RDBMS) are enormously powerful and versatile.  For the most part, their requirement of strict column typing and frequent use of formal foreign keys and constraints is a great boon for data science.  While specific databases vary greatly in how well normalized, indexed, and designed they are—not every organization has or utilizes a database engineer specifically—even somewhat informally assembled databases have many desirable properties for data science.  Not all relational databases are *tidy*, but they all take you several large steps in that direction.

    Working with relational databases requires some knowledge of Structured Query Language (SQL).  For small data, and perhaps for medium-sized data, you can get by with reading entire tables into memory as data frames.  Operations like filtering, sorting, grouping, and even joins can be performed with data frame libraries.  However, it is much more efficient if you are able to do these kinds of operations directly at the database level; it is an absolute necessity when working with *big data*.  A database that has millions or billions of records, distributed across tens or hundreds of related tables, can itself quickly produce the hundreds of thousands of rows (tuples) that you need for the task at hand.  But loading all of these rows into memory is either unnecessary or simply impossible.

    There are many excellent books and tutorials on SQL.  I do not have a specific one to recommend over others, but finding a suitable text to get up to speed—if you are not already—is not difficult.  The general concepts of `GROUP BY`, `JOIN`, and `WHERE` clauses are the main things you should know in working with data.  If you have a bit more control over the database you pull data from, knowing something about how to intelligently index tables, and optimize slow queries by reformulation and looking at `EXPLAIN` output, is helpful.  However, it is quite likely that you will not have full access to database administration. If you do have such access: be careful!

    For this book, I use a local **PostgreSQL** server to illustrate APIs.  I find that PostgreSQL is vastly better at query optimization than is its main open source competitor, **MySQL**.  Both behave equally well with careful index tuning, but generally PostgreSQL is much faster for queries that must be optimized on an ad hoc basis by the query planner.  In general, almost all of the APIs I show will be nearly identical across drivers in Python or in R (and in most other languages) whether you use PostgreSQL, MySQL, Oracle DB, DB2, SQL Server, or any other RDBMS.  The Python DB-API, in particular, is well standardized across drivers.  

    Even the single-file RDBMS, **SQLite3**, which is included in the Python standard library is almost DB-API compliant (and `.sqlite` is a very good storage format).

    The script `src/db_setup.py` in the repository for this book automates setting up the same database configuration on your system we reference in this book. Installation of an RDBMS is not addressed in this book; see the instructions accompanying your database software. If you use a system other than PostgreSQL (or host it somewhere other than on your local machine, such as on a cloud pro) you'll need to make small changes to the setup script.

    A key step in working with a database from Python is creating a *connection* to the DB.
    """)


@app.cell
def _():
    import psycopg

    user = "cleaning"
    pwd = "data"
    host = "localhost"
    port = "5432"
    db = "dirty"
    conn = psycopg.connect(
        f"""
        user={user} 
        password={pwd}
        host={host}
        port={port}
        dbname={db} 
        """
    )
    print(
        [t[0] for t in conn.execute("""
        SELECT table_name 
        FROM information_schema.tables
        WHERE table_schema = 'public';""")
        ]
    )
    return conn, db, host, port, pwd, user


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This connection object will be used in subsequent code in this book.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Massaging Data Types

    I used the mutlicsv data discussed in this chapter to populate a table with the following schema.  These metadata values are defined in the RDBMS itself.  Within this section, we will work with the elaborate and precise data types that relational databases provide.

    | Column    | Data Type | Data Width
    |----------:|:----------|------------
    | index     | integer   | 32
    | timestamp | timestamp without time zone | 8
    | id        | smallint  | 16
    | name      | character | 10
    | x         | numeric   |  6
    | y         | real      | 24

    This data is the based on the multicsv files we saw earlier, but I have added more specific data types on the fields.  The PostgreSQL "data width" shown is a bit odd; it mixes bit length with byte length depending on the type.  Moreover, for the floating-point `y` it shows the bit length of the mantissa, not of the entire 32-bit memory word.  But in general we can see that different columns have different specific types.

    When designing tables, database engineers generally try to choose data widths that are sufficient for a purpose, but also as small as the requirement allows.  If you need to store billions of person ages, for example, a 128-bit integer could certainly hold those numbers, but an 8-bit integer can also hold all the values that can occur using 1/16th as much storage space.

    Using the Python DB-API loses some data type information.  It does *pretty well*, but Python does not have a full range of native types.  The fractional numbers are accurately stored as either `Decimal` or native floating-point, but the specific bit lengths are lost.  Likewise, the integer is a Python integer of unbounded size.  The `name` strings are always 10 characters long, but for most purposes we probably want to take off the trailing whitespace.
    """)


@app.cell
def _(conn):
    query = "SELECT * FROM multicsv"
    with conn.cursor() as _cur:
        _cur.execute(query)
        for val in _cur.fetchone():
            print(f"{str(val):>20} {type(val)}")
    return (query,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the last few years, and with newer data frame library versions, the preservation of type information in data frames has improved greatly.  Polars, for example, keeps all the data type information provided by PostgreSQL (at least in our data).  For example, integer bitwidths are preserved, as is the distinction between float and decimal fractional numbers.
    """)


@app.cell
def _(db, host, pl, port, pwd, query, user):
    pg_uri = f"postgresql://{user}:{pwd}@{host}:{port}/{db}"
    multi_sql = pl.read_database_uri(query, pg_uri)
    for col in multi_sql.columns:
        print(f"{col:>10} {multi_sql[col].dtype}")
    return (pg_uri,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Pandas currently remains more approximate in its preservation of database column data types. There is only one type if integer it preserves and one type of fractional numbr.
    """)


@app.cell
def _(pd, pg_uri, query):
    # Pandas wishes to rely on sqlalchemy
    from sqlalchemy import create_engine
    engine = create_engine(pg_uri)
    print(pd.read_sql(query, engine).dtypes)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The underlying connection library, `psycopg` does provide full SQL data type information.  This includes the PostgreSQL type codes.  Those are thoroughly obscure but can be looked up; AI assistants will certainly be able to help you figure them out as well. There is a bit of nuance around the sized "numeric" type that database systems provide and that specify configurable "digits after the decimal point." This will never be fully numerically equivalent to IEEE-754 floating point numbers.<sup>decimal</sup>
    """)


@app.cell
def _(conn, query):
    with conn.cursor() as _cur:
        _cur.execute(query)
        for col_info in _cur.description:
            print(col_info)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div id="decimal" class="footnote">
    <span class="footnote-label">decimal</span>
    Working with Decimal numbers is tricker than other types.  Python's standard library <code>decimal</code> module complies with IBM’s General Decimal Arithmetic Specification (http://speleotrove.com/decimal/); databases, however, do not.<br/>  

    In particular, the IBM 1981 spec (with numerous updates) allows each <i>operation</i> to be performed within some chosen "decimal context" that gives precision, rounding rules, and other things.  This is simply <i>different</i> from having a decimal precision <i>per column</i>, with no specific control of rounding rules.<br/>

    We can usually ignore these nuances; however, they mean that some operations may produce subtly different results working in Python versus working in SQL.  The issues arise most often in civil engineering and banking/finance rather than in general data analysis.
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Repeating in R

    For the most part, the steps for reading in SQL data in R are similar to those in Python.  And so are the pitfalls around getting data types just right.  We can see that the data types are the roughly the same approximations of the database types as Pandas provides.
    """)


@app.cell
def _(db, host, port, pwd, user):
    # Some re-used R prelude code for SQL
    r_setup = f"""
      library(tibble)
      library(RPostgres)
      con <- dbConnect(
        dbDriver("Postgres"),
        dbname = "{db}",
        host = "{host}",
        port = {port},
        user = "{user}",
        password = "{pwd}"
      )
    """
    return (r_setup,)


@app.cell
def _(R, query, r_setup):
    R(f"""
      {r_setup}
      tibble(dbGetQuery(con, "{query}"))
    """)

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Working with SQL databases, we often produce data frames that are not directly database tables (nor simply the first few rows, as in examples here), but rather some more complex manipulation or combination of that data.  Joins are probably the most interesting case here since they take data from multiple tables.  But grouping and aggregation is also frequently useful, and might reduce a million rows to a thousand summary descriptions, for example, which might be our goal.
    """)


@app.cell
def _(R, r_setup):
    R(f"""
      {r_setup}
      sql <- "SELECT max(x) AS max_x, max(y) AS max_y,
          name, count(name)
          FROM multicsv
          WHERE id > 1050
          GROUP BY name
          ORDER BY count(name) DESC;"
  
      tibble(dbGetQuery(con, sql))
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Where SQL Goes Wrong (And How to Notice It)

    For the following example, I started with a data set that described Amtrak train stations in 2012.  Many of the fields initially present were discarded, but some others were manipulated to illustrate some points.  Think of this as "fake data" even though it is derived from a genuine data set.  In particular, the column `Visitors` is invented whole cloth; I have never seen visitor count data, nor do I know if it is collected anywhere. It is just numbers that will have a pattern.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On the face of it—other than the telling name of the table we read in—nothing looks out of place.  Let us look for problems.  Notice that the tests below will, in a way, be anomaly detection, which is discussed in a later chapter.  However, the anomalies we find are specific to SQL data typing.

    String fields in RDBMS's are prone to truncation if specific character lengths are given.  Modern database systems also have a `VARCHAR` or `TEXT` type for unlimited length strings, but often specific lengths are used in practice.  To a certain degree, database operations can be more efficient with known text lengths, so the choice is not simple foolishness.  But whatever the reason, you will find such fixed lengths frequently in practice.  In particular, the `StationName` column is defined as `CHAR(20)`.  The question is: is that a problem?

    Knowing the character length will not automatically answer the question we care about.  Perhaps Amtrak regulation requires a certain length of all station names.  This is domain-specific knowledge that you may not have as a data scientist.  In fact, the domain experts may not have it either, because it has not been analyzed or because rules have changed over time.  Let us analyze the data itself.

    Moreover, even if a database field is currently variable length or very long, it is quite possible that a column was altered over the life of a DB, or that a migration occurred.  Unfortunately, multiple generations of old data that may each have been corrupted in their own ways can obscure detection.

    One place you may encounter this problem data history is with dates in older data sets where two digit years were used.  The "Y2K" issue had to be addressed two decades ago for active database systems—for example, I spent the calendar year of 1998 predominantly concerned with this issue—but there remain some infrequently accessed legacy data stores that will fail on this ambiguity.  If the character string '34' is stored in a column named `YEAR`, does it refer to something that happened in the 20th century or an anticipated future event a decade after this book is being written? Some domain knowledge is needed to answer this.

    Some rather concise Pandas code can tell us something useful.  A first step is cleaning the padding in the fixed length character field.  The whitespace padding is not generally useful in our code.  After that we can look at the length of each value, count the number of records per length, and sort by those lengths, to produce a histogram.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The pattern is even more striking if we visualize it.  Clearly station names bump up against that 20 character width.  This is not quite yet a smoking gun, but it is very suggestive.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We want to be careful not to attribute an underlying phenomenon as a *data artifact*.  For example, in preparing this section, I started analyzing a collection of Twitter 2015 tweets.  Those naturally form a similar pattern of "bumping up" against 140 characters—but I realized that they do this because of a limit in the accurate underlying data, not as a data artifact. However, the Twitter histogram curve looks similar to that for station names.  I am aware that Twitter doubled its limit in 2018; I would expect an aggregated collection over time to show asymptotes at both 140 and 280, but as a "natural" phenomenon.

    If the character width limit changed over the history of our data, we might see a pattern of multiple soft limits.  These are likely to be harder to discern, especially if those limits are significantly larger than 20 characters to start with.  Before we absolutely conclude that we have a *data artifact* rather than, for example, an Amtrak naming rule, let us look at the concrete data.  This is not impractical when we start with a thousand rows, but it becomes more difficult with a million rows.  Using Pandas' `.sample()` method is often a good way to view a random subset of rows matching some filter, but here we just display the first and last few.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It is reasonable to conclude from our examined data that truncation is an authentic problem here.  Many of the samples have words terminated in their middle at character length.  Remediating it is another decision and more effort.  Perhaps we can obtain the full texts as a followup; if we are lucky the prefixes will uniquely match full strings.  Of course, quite likely, the real data is just lost.  If we only care about uniqueness, this is likely not to be a big problem (the three letter codes are already unique).  However, if our analysis concerns the missing data itself we may not be able to proceed at all. Perhaps we can decide in a problem-specific way that prefixes nonetheless are a representative sample of what we are analyzing.

    ---
    A similar issue arises with numbers of fixed lengths.  Floating-point numbers might lose desired precision, but integers might wrap and/or clip.  We can examine the `Visitors` column and determine that it stores a 16-bit `SMALLINT`.  Which is to say, it cannot represent values greater than 32,767.  Perhaps that is more visitors than any single station will plausibly have. Or perhaps we will see data corruption.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this case, the bumping against the limit is a strong signal. An extra hint here is the specific limit reached. It is one of those special numbers you should learn to recognize.  Signed integers of bit-length N range from $-2^{N-1}$ up to $2^{N-1}-1$.  Unsigned integers range from $0$ to $2^N$.  32,767 is $2^{16}-1$.  However, for various programming reasons, numbers one (or a few) shy of a data type bound also frequently occur.  In general, if you ever see a measurement that is exactly one of these bounds, you should take a second look and think about whether it might be an artifactual number rather than a genuine value.  This is a good rule even outside the context of databases.

    A possibly more difficult issue to address is when values wrap instead.  Depending on the tools you use, large positive integers might wrap around to negative integers.  Many RDBMS's—including PostgreSQL—will simply refuse transactions with unacceptable values rather than allow them to occur.  But different systems vary.  Wrapping on sign is obvious in the case of counts that are non-zero by their nature, but for values where both positive and negative numbers make sense, detection is harder.

    For example, in this Polars Series example, which is cast to a short integer type, we see values around positive and negative 15 thousand, both as genuine elements and as artifacts of a type cast. For Polars, this value wrapping is disabled by default, and with no `wrap_numerical` argument, the `.cast()` will simply raise an exception. Other libraries are less strict.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In a case like this, we simply need to acquire enough domain expertise to know whether the out of bounds values that might wrap can ever be sensible measurements.  I.e. is 50,000 reasonable for this hypothetical measure? If all reasonable observations are of numbers in the hundreds, wrapping at 32 thousand is not a large concern.  It is *conceivable* that some reasonable value got there as a wrap from an unreasonable one; but wrong values can occur for a vast array of reasons, and this would not be an unduly large concern.

    Note that integers and floating-point numbers only come, on widespread computer architectures, in sizes of 8, 16, 32, 64, and 128-bits.  For integers those might be signed or unsigned, which would halve or double the maximum number representable.  These maximum values representable within these different bit widths are starkly different from each other.  A rule of thumb, if you can choose the integer representation, is to leave an order-of-magnitude padding from the largest magnitude you *expect* to occur.  However, sometimes even an order-of-magnitude does not set a good bound on unexpected (but accurate) values.

    For example, in our hypothetical visitor count, perhaps a maximum of around 20k was reasonably anticipated, but over the years, that got as high as 35k, leading to the effect we see in the plot (of hypothetical data).  Allowing for 9,223,372,036,854,775,807 $(2^{63}-1)$ visitors to a station might have seemed like unecessary overhead to the initial database engineers.  However, a 32-bit integer, with a maximum of 2,147,483,647 $(2^{31}-1)$ would have been a better choice, even though the actual maximum remains far larger than will ever be observed.

    Let us turn now to some other data formats you are likely to work with, generally binary data formats, often used for scientific requirements.

    ## Other Formats

    A variety of data formats that you may encounter can be used for holding tabular data.  For the most part these do not introduce any special new cleanliness concerns that we have not addressed in earlier sections.  Properties of the data themselves are discussed in later chapters.  The data type options vary between storage formats, but the same kinds of general concerns that we discussed with RDBMS's apply to all of them.  In the main, from the perspective of this book, these formats simply require somewhat different APIs to get at their underlying data, but all provide data types per column.  The formats addressed herein are not an exhaustive list, and clearly new ones may arise or increase in significance after the time of this writing.  But the principles of access should be similar for formats not discussed.

    The closely related formats **HDF5** and **NetCDF** (discussed below) are largely interoperable, and both provide ways of storing multiple arrays, each with metadata associated and also allowing highly dimensional data, not simply tabular 2-D arrays.  Unlike with the data frame model, arrays within these scientific formats are of homogeneous type throughout.  That is, there is no mechanism (by design) to store a text column and a numeric column within the same object, nor even numeric columns of different bit-widths.  However, since they allow multiple arrays in the same file, full generality is available, just in a different way than within the SQL or data frame model.

    **SQLite** (discussed below) is a file format that provides a relational database, consisting potentially of multiple tables, within a single file.  It is extremely widely used, being present and used everywhere from on every iOS and Android device up to the largest supercomputer clusters.  An interface for SQLite is part of the Python standard library and is available for nearly all other programming languages.

    **Apache Parquet** (discussed below) is a column-oriented data store.  What this amounts to is simply a way to store data frames or tables to disk, but in a manner that optimizes common operations that typically vectorize along columns rather than along rows.  A similar philosophy motivates columnar RDBMS's like **Apache Cassandra** and **MonetDB**, both of which are SQL databases, simply with different query optimization possibilities.  **kdb+** is an older, and non-SQL, approach to a similar problem.  PostgreSQL and **MariaDB**<sup><i>mariadb</i></sup> also both have optional storage formats that use column organization.  Generally these internal optimizations are not direct concerns for data science, but Parquet requires its own non-SQL APIs.

    <div id="mariadb" class="footnote">
    <span class="footnote-label">mariadb</span>
    MariaDB is a fork of MySQL, created by MySQL creator Monty Widenius.  It was motivated by intellectual property freedom concerns after Oracle acquired MySQL in 2009.  For the most part, the design and features are similar to those of MySQL, although some advanced features have diverged since that split.  You may be using MariaDB, in fact, even if you are unaware of doing so, since the shell tool and drivers still generally retain the name <code>mysql</code> for compatibility.
    </div>

    ---
    There are a number of binary data formats that are reasonably widely used, but I do not specifically discuss in this book.  Many other formats have their own virtues, but I have attempted to limit the discussion to the handful that I feel you are *most likely* to encounter in regular work as a data scientist.  Some additional formats are listed below, with characterization mostly adapted from their respective home pages.  You can see in the descriptions which discussed formats they most resemble, and generally the identical data integrity and quality concerns apply as in the formats I discuss.  Differences are primarily in performance characteristics: how big are the files on disk, how fast can they be read and written under different scenarios, and so on.

    * **Feather** (and **Arrow**): Feather is basically a direct serialization of the Arrow in-memory format for storage on disk with a very thin adaptor layer.
    Apache Arrow is a development platform for in-memory analytics. It specifies a standardized language-independent columnar memory format for flat and hierarchical data, organized for efficient analytic operations on modern hardware.

    * **Apache Avro**: Avro is a data serialization system that provides rich data structures, a compact, fast, binary data format, and a container file to store persistent data.  It integrates with dynamic languages without code generation being needed (unlike in similar systems such as **Thrift** and **Protocol Buffers**).

    * **bcolz**: As described by the project.
    bcolz provides columnar, chunked data containers that can be compressed either in-memory and on-disk. Column storage allows for efficiently querying tables, as well as for cheap column addition and removal. It is based on NumPy, and uses it as the standard data container to communicate with bcolz objects, but it also comes with support for import/export facilities to/from HDF5/PyTables tables and pandas dataframes.

    * **Zarr**: As described by the project.
    Zarr provides classes and functions for working with N-dimensional arrays that behave like NumPy arrays but whose data is divided into chunks and each chunk is compressed. If you are already familiar with HDF5 then Zarr arrays provide similar functionality, but with some additional flexibility.

    ### HDF5 and NetCDF-4

    There is a slightly convoluted history of the Hierarchical Data Format, which was begun by the National Center for Supercomputing Applications (NCSA) in 1987.  HDF4 was significantly over-engineered, and is far less widely used now.  HDF5 simplified the file structure of HDF4.  It consists of *datasets*, which are multidimensional arrays of a single data type, and *groups*, which are container structures holding datasets and other groups.  Both groups and datasets may have attributes attached to them, which are any pieces of named metadata.  What this, in effect, does is emulate a filesystem within a single file.  The nodes or "files" within this virtual filesystem are array objects.  Generally, a single HDF5 file will contain a variety of related data for working with the same underlying problem.

    The Network Common Data Form (NetCDF) is a library of functions for storing and retrieving array data.  The project itself is nearly as old as HDF, and is an open standard that was developed and supported by a variety of scientific agencies. As of its version 4, it supports using HDF5 as storage backend; earlier versions used some other file formats, and current NetCDF software requires continued support for those older formats.  Occasionally NetCDF-4 files do enough special things with their contents that reading them with generic HDF5 libraries is awkward.

    Generic HDF5 files typically have an extension of `.h5`, `.hdf5`, `.hdf`, or `.he5`.  These should all represent the same binary format, and other extensions occur sometimes too. Some corresponding extensions for HDF4 also exist.  Oddly, even though NetCDF can consist of numerous underlying file formats, they all seem standardized on the `.nc` extension.

    #### Tools and Libraries

    Although I generally do not rely on GUI tools, in the case of viewing the fairly complex structure of HDF5, they can help.  For example, a file from NASA's Earth Science Data collection is included in this book's sample data repository.  Overall, NASA collects petabytes of Users can freely register to obtain data sets from NASA, which in aggregate is petabytes of information.  This particular HDF5/NetCDF file contains datasets for surface pressure, vertical temperature profiles, surface and vertical wind profiles, tropopause pressure, boundary layer top pressure, and surface geopotential for a 98 minute period.  In particular, some of the data is spatially 3-dimensional.

    A view of a small portion of the data using the open source viewer **[HDF Compass](https://hdf-compass.readthedocs.io/en/latest/index.html)** illustrates some of the structure.  The particular dataset viewed is one of 16 in the file.  This DELP dataset is about *pressure thickness*, and contains both an array of 32-bit values and 8 attributes describing the dataset.  You can see in the screenshot below that this particular GUI tool presents the 3rd dimension as a selection widget, and the first two dimensions in a tabular view.

    mo.image("img/HDFCompass.png", alt="HDF Compass NASA data", width="65%", caption="HDF Compass NASA Data")

    Within Python, there are two popular open source libraries for working with HDF5, **PyTables** and **h5py**.  For working with NetCDF specifically, there is a library **netcdf4-python** as well.  If you wish to read data from HDF5 files, and not to add NetCDF specific metadata, one of the general HDF5 tools is fine (h5py handles special metadata better than PyTables).

    PyTables and h5py have moderately different attitudes.  H5py stays close to HDF5 spec itself while PyTables attempts to provide a higher-level "Pythonic" interface.  PyTables has the advantage that its data model borrows from, and acknowledges, a library for XML access that this author wrote way back in 2000; however, that advantage may be less relevant for general readers than for me personally.  In the R world, the library **rhdf5** is available.

    In libraries for working with HDF5 data, a degree of laziness is allowed when dealing with large data sets.  In the Python interfaces, data sets are virtualized NumPy arrays; importantly you can perform slice operations into these arrays, and only actually read into memory the indicated data.  You may be dealing with terabytes of underlying information, but process or modify only megabytes at a time (or at all), with efficient reading and writing from regions of on disk arrays.

    The names for data files used by NASA are verbose but contain detailed indication in the names themselves of the nature of the data sets within them.  Let us open one file, and take a look at a summary of its data sets.  We will show the data set name, its dimensions, its data type, its shape, and the 'units' attribute that these all happen to have.  In general, attributes may have any names, but NASA has conventions about which to use.
    """)


@app.cell
def _(pl):
    int_series = pl.Series([100, 200, 15_000, 50_000, -15_000, -50_000])
    int_series.cast(pl.Int16, wrap_numerical=True)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can lazily create a memory view into only part of one of the dataset arrays.  In the example, we have opened in read-only mode, but if we had opened using the `'r+'` or `'a'` modes we could change the file.  Use the `'w'` mode with extreme caution since it will overwrite an existing file.  If the mode allows modification on disk, calling `data.flush()` or `data.close()` will write any changes back to the HDF5 source.

    Let us create a view of only a small section of the 3-dimensional V dataset.  We are not particularly concerned here with understanding the domain of the data, but just demonstrating the APIs.  In particular, notice that we have used a stride in one dimension to show that the general NumPy style of complex memory views is available.  Only the data referenced is actually put into main memory while the rest stays on disk.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If we modify the data in the view `middle`, it will be written back when we flush or close the handle (if not in read-only mode).  We might also use our data slice for other computations or data science purposes.  For example, perhaps such a selection acts as tensors that are input into a neural network.  In a simpler case, perhaps we simply want to find some statistics or reduction/abstraction on the data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    Working with HDF5 files in R—or most any other language—is generally similar to doing so from Python. Let us take a look with the R library **rhdf5**.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    You may notice that the order of dimensions is transposed in R versus Python, so we have to account for that in our selection of a region of interest.  However, generally the operation of slicing in R is very similar to that in NumPy.  The function `h5save()` is used to write data that was modified back to disk.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    The NASA data shown does not use group hierarchies, only top-level datasets.  Let us look at a toy data collection that nests groups and datasets.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We see that we have a 4-dimensional array of integer data.  Perhaps some metadata description was attached to it as well.  Let us also view—and then modify—some section of the data since we have opened in `'r+'` mode.  After we change the data, we can write it back to disk.  We could similarly change or add attributes in a regular dictionary style; for instance:
    ```python
    dset.attrs[mykey] = myvalue
    ```
    Let us show a slice from the dataset.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now we modify the same slice of data we displayed, then close the file handle to write it back to disk.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can walk the hierarchy in Python's `h5py` package, but it is somewhat manual to loop through paths.  R's `rhdf5` provides a nice utility function `h5ls()` that lets us see more of the structure of this test file.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### SQLite

    In essence, SQLite is simply another RDBMS from the point of view of a data scientist.  For a developer or systems engineer, it has some special properties, but for readers of this book, you will get data from an SQLite file via SQL queries.  Somewhat similarly to HDF5, an SQLite file—often given extensions `.sqlite`, `.db`, or `.db3` (but not as standardized as with some file types)—can contain many tables.  In SQL, we automatically get joins and subqueries to combine data from multiple tables, whereas there is no similar standard about combining data from multiple HDF5 datasets.

    The SQLite3 data format and server is extremely efficient, and queries are usually fast.  As with other SQL databases, it operates with *atomic transactions* that succeed or fail in their entirety.  This prevents a database from reaching a logically inconsistent state. However, it does not have a concurrent access model.  Or rather, it does not allow multiple simultaneous writers to a common database in the way that server-based RDBMSs do.  Many reader clients may open the same file simultaneously without difficulty; it only bogs down when many clients wish to perform write transactions.  There are ways to address this situation, but they are outside the scope of this particular book.

    An important advantage of SQLite over other RDBMS's is that distributing the single file that makes up the database is dead simple.  With other systems, you need to add credentials, and firewall rules, and the like, to give new users access; or alternately you need to export the  needed data to another format, typically CSV, that is both slow and somewhat lossy (i.e. data types).

    Data typing in SQLite is something of a chimera.  There are few basic data types, which we will discuss.  However, unlike nearly every other SQL database, SQLite carries data types per value, not per column.  This would seem to run into the same fragility that was discussed around spreadsheets, but in practice it is far less of a problem than with those.  One reason the types-per-value is not as much of a concern is because of the interface used to populate them; it is highly unusual to edit individual values in SQLite interactively, and far more common to issue programmatic SQL commands to INSERT or UPDATE many rows with data from a common source.

    However, apart from the data types, SQLite has a concept called *type affinity*.  Each column is given a preferred type that does not *prevent* other data types from occurring, but does nudge the preference toward the affinity of the column.  We can run the tool `sqlite` from the command line to get to the interactive SQLite prompt. For example (adapted from SQLite documentation):
    ```sql
    sqlite> CREATE TABLE mytable(a SMALLINT, b VARCHAR(10), c REAL);
    sqlite> INSERT INTO mytable(a, b, c) VALUES('123', 456, 789);
    ```
    Here a row will be inserted with an integer in the `a` column, TEXT in the `b` column, and a floating-point in the `c` column.  SQL syntax itself is loosely typed, but the underlying database makes type/casting decisions.  This is true of other RDBMS's too, but those are stricter about column data types.  So we can also run this in SQLite, which will fail with other databases:
    ```sql
    sqlite> INSERT INTO mytable(a, b, c) VALUES('xyz', 3.14, '2.71');
    ```
    Let us see what results:
    ```sql
    sqlite> SELECT * FROM mytable;
    123|456|789.0
    xyz|3.14|2.71
    ```

    The SQLite interactive shell does not make data types entirely obvious, but running a query in Python will do so.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Column `a` prefers to hold an integer if it is set with something it can interpret as an integer, but will fall back to a more general data type if required.  Likewise, column `c` prefers a float, and it can interpret either an unquoted integer or a float-like string as such.

    The actual data types in SQLite are *exclusively* NULL, INTEGER, REAL, TEXT, and BLOB.  However, most of the type names in other SQL databases are aliases for these simple types.  We see that in the example, where `VARCHAR(10)` is an alias for `TEXT` and `SMALLINT` is an alias for `INTEGER`.  REAL values are always represented as 64-bit floating-point numbers.  Within INTEGER values, bit lengths of 1, 2, 3, 4, 6, or 8 are chosen for storage efficiency.  There is no datetime type in SQLite storage, but time-oriented SQL functions are happy to accept any of TEXT (ISO-8601 strings), REAL (days since November 24, 4714 B.C), or INTEGER (seconds since 1970-01-01T00:00:00).

    The overall takeaway for working with SQLite databases is that possibly a little extra care is needed in double checking your data types when reading data, but for the most part you can pretend it is strongly typed per column.  Truncation, clipping, and wrap-around issues will not occur.  There is no actual decimal data type, but only aliases; for data science—versus accounting or finance—this is rarely a concern.  But usual caveats about floating-point rounding issues will apply.

    ### Apache Parquet

    The Parquet format grew out of the **Hadoop** ecosystem, but at heart is simply an optimized, column-oriented file format for storing table-like data.  Parquet has a type system that focuses on numeric types.  It is not quite as simplified as SQLite, but also eschews providing every possible bit length, as NumPy or C/C++ do,  for example.  All integer types are signed. Everything that is not numeric is a byte-array that is cast for the needed purpose at the application level (i.e. not the storage format level).

    Having grown out of Hadoop tools, Parquet is especially well optimized for parallel computation.  A Parquet "file" is actually a directory containing a number of data files, with a `_metadata` file in that directory describing the layout and other details.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Sometimes the file system is a parallel and distributed system such as Hadoop File System (**HDS**) that further supports computational efficiency on large data sets.  In such case, Parquet does various clever sharding of data, efficient compression (using varying strategies), optimization of contiguous reads, and has been analyzed and revised to improve its typical use cases, for both speed and storage size.

    Some of the tools or libraries supporting Parquet are **Apache Hive**, **Cloudera Impala**, **Apache Pig**, and **Apache Spark**, all of which live in the parallel computation space.  However, there are available interfaces for Python and R as well (and other languages).  Many of the higher level tools address Parquet data with an SQL layer.

    For Python, the libraries **pyarrow** and **fastparquet** provide a direct interface to the file format.  While these libraries are general, they are designed primarily to translate Parquet data into data frames (usually Pandas, sometimes Dask, Vaex, or others).  Within the R world, **sparklyr** is an interface into Spark, but requires a running Spark instance (a local installation is fine).  The **arrow** package is a direct reader, similar to the Python libraries.

    In general, if you are working with genuinely big data, the Hadoop or Spark tools—accompanied by appropriate computing clusters—are a good choice.  Dask is an approach to parallelism on Python, which is very good; other approaches like MPI are available for R, Python, and many other languages.  However, Hadoop and Spark are the tools to which the most attention has been paid in regard to efficient and large scale parallel computation.

    Even if you only need to worry about medium sized data (hundred of thousands to millions of rows) rather than big data (hundreds of millions to billions of rows), Parquet is still a fast format to work with.  Moreover, it has the generally desirable property of typing data by column that makes data at least one small step closer to being clean and tidy.

    As an example, let us read the medium sized data set we generated earlier with Dask.  Both Pandas and Dask will use either pyarrow or fastparquet, depending on what is installed.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We could distribute the below read using `dask.dataframe` and just the same syntax, i.e. `dd.read_parquet(...)`.  For large data sets the this could keep the inactive segments out of core and distribute work over all the cores on the local machine.  However, for medium to small data like this, Pandas is faster in avoiding the coordination overhead.

    Although we have utilized the concept of data frames already, using both Python with Pandas and R with tibbles, it is worth looking at just what the underlying abstraction consists of.  We will briefly look at a number of different data frame implementations in varying programming languages to understand what they have in common (with is a lot).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Data Frames

    A large number of libraries across almost as many programming languages support the data frame abstraction.  Most data scientists find this abstraction to be powerful, and even their preferred way of processing data.  Data frames allow an easy expression of many of the same fundamental concepts or operations as does SQL, but within the particular programming language and memory space of the rest of their program.  SQL—even when it actually addresses a purely local database such as SQLite—is always more of a "remote fetch" than interactive exploration that data frames allow.

    These operations consist, in the main, of filtering, grouping, aggregation, sorting, and vectorized function application.  Generally, all data frame libraries allow for a "fluent" programming style that chains together these operations in some order to produce a final result; that final (or at least working) result is usually itself either a data frame or a scalar value.  Sometimes a visualization is relevant for such a processed result, and most data frame tools integrate seamlessly with visualization libraries.

    The goal, of course, of these fluent chained operations is to describe a reproducible work flow.  Exploration of various data modifications can be built up step by step, with intermediate results often providing hints that you might have gone wrong or a degree of reassurance that your path is correct.  At the end of that exploration, you will have an expression of a composite transformation of data that can be reused with new data from the domain and problem you are addressing.  Comments in code and accompanying these chains, or pipelines, always make life easier for both you and other readers of code.

    Those libraries that are distributed and/or out-of-core allow working with large data sets rather seamlessly.  Which is to say that the data frame abstraction scales almost unboundedly, even if particular libraries have some rough limits.  In this section, I will present similar code using a number of data frame libraries, commenting briefly on the strengths, weaknesses, and differences among them.  This book generally utilizes Python with Pandas, and to a somewhat lesser extent R with tibbles.  We will see the conceptual and usage similarity of those libraries with other libraries in Python/R (Vaex, data.table), and even with other programming languages such as Scala/Spark or Bash with **coreutils**.  Many data scientists use Spark, in particular; whatever specific tools you use, the concepts throughout should translate easily, especially where data frame approaches are available.

    Most of the code in this book will use Pandas.  Python is, as of this writing, the most widely used language for data science, and Pandas is, by a large margin, its most widely used data frame library.  In fact, several of the "competing" libraries themselves utilize Pandas as an internal component.  However, in this section, I would like to illustrate and emphasize how similar all of these libraries are.  For that purpose, I am going to perform the same task using a number of these libraries.

    There are a great many operations and pipelines, many quite complex, that can be accomplished with data frames.  This brief section is not a tutorial on any of the specific libraries, but only a glimpse into the shared style of expressing data manipulation and the smaller differences among the different tools.

    With each data frame library, we will do the following:
    1. Filter based on a comparison of two columns, `x` and `y`
    2. Vectorize derived value from one column of the comparison, `y`
    3. Group data having common value in another column, `name`
    4. Aggregate data in a grouped column, `x`
    5. Sort data based on a computed column, `Mean_x`
    6. For illustration, display the first 5 rows of result

    ### Spark/Scala

    As a starting point, I would like to illustrate a pipeline of steps using the distributed computing framework, Spark, and its native programming language, Scala.  Bindings into Spark from Python, R, and other languages also exist, but incur a certain degree of translation overhead that slow operations.  This pipeline takes the sample Dask data set shown in other examples in this chapter, and performs all of the basic operations mentioned on the data set.<sup><i>setup</i></sup>

    <div id="setup" class="footnote">
    <span class="footnote-label">setup</span>
    Configuring and replicating the environment used by this book for the Python and R code is described in the accompanying repository.  However, configuring Hadoop and Spark are separate steps that are not quite so easy to encapsulate in a few configuration files.  The steps are not <i>difficult</i>, but you will need to follow the official documentation accompanying these tools, or other tutorials available online.
    </div>

    The next few lines were run inside the Spark shell.  For composition of this book, a local instance of Hadoop and Spark were running, but this could as easily be a connection to a remote cluster.  Upon launch you will see something similar to this:
    ```
    Spark context Web UI available at http://popkdm:4040
    Spark context available as 'sc' (master = local[*], app id = local-1582775303458).
    Spark session available as 'spark'.
    Welcome to
    ____              __
    / __/__  ___ _____/ /__
    _\ \/ _ \/ _ `/ __/  '_/
    /___/ .__/\_,_/_/ /_/\_\   version 2.4.5
    /_/
    Using Scala version 2.11.12 (OpenJDK 64-Bit Server VM, Java 11.0.6)
    Type in expressions to have them evaluated.
    Type :help for more information.
    ```

    In the shell, we can read in the collection of CSV files in a common directory.  Many other data sources are likewise available under a similar interface.  We allow inference of data types and use of the column headers to name fields.  The pipe symbols (`|`) are simply part of the Spark shell interface to indicate a continuation line; they are not themselves the Scala code.

    ```scala
    scala> val df = spark.read.       // Local file or Hadoop resource
    |     options(Map("inferSchema"->"true","header"->"true")).
    |     csv("data/multicsv/")  // Directory of multiple CSVs
    df: org.apache.spark.sql.DataFrame = [
    timestamp: timestamp, id: int ... 3 more fields]
    ```

    The fluent code below simply performs the intended steps in order.

    ```
    scala> df.  // Working with loaded DataFrame
    | filter($"x" > ($"y" + 1)).  // x more than y+1 (per row)
    | groupBy($"name").           // group together same name
    | agg(avg($"x") as "Mean_x"). // mean within each group
    | sort($"Mean_x").            // order data by new column
    | show(5)
    +------+------------------+
    |  name|            Mean_x|
    +------+------------------+
    |   Ray|0.6625697073245446|
    |Ursula|0.6628107271270461|
    |Xavier|0.6641165295855926|
    | Wendy|0.6642381725604264|
    | Kevin| 0.664836301676443|
    +------+------------------+
    only showing top 5 rows
    ```

    ### Pandas and Derived Wrappers

    A number of libraries either emulate the Pandas API or directly utilize it as a dependency.  Dask and **Modin** both directly wrap Pandas, and partition one native DataFrame into many separate Pandas DataFrames.  A method on the native DataFrame is usually dispatched to the underlying corresponding Pandas method per-DataFrame.  Although Modin can use either Dask or **Ray** as its parallel/cluster execution back-end, Modin differs from Dask in being *eager* in its execution model.

    Dask is a general purpose execution back-end, with its `dask.dataframe` subpackage being only one component.  Much of what Dask does is similar to the library Ray, which Modin may also use if desired (benchmarks as of this writing mildly favor Ray, depending on use-case).  Most Pandas API method calls in Dask initially only build a directed-acyclic graph (DAG) of the required operations.  Computation is only performed when the `.compute()` method of a built DAG is called.  The example below uses Dask, but it would look exactly the same with Modin except for the final `.compute()` and an initial `import modin.pandas as pd`.

    **cuDF** is another library that follows Pandas' API very closely, but it executes methods on CUDA GPUs.  Since the underlying execution is on an entirely different kind of chip architecture, cuDF does not share code with Pandas, nor wrap Pandas.  But almost all API calls will be identical, but often vastly faster if you have a recent CUDA GPU on your system.  Like Pandas and Modin, cuDF is eager in its execution model.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The operations in the Pandas style below look very similar to those in Spark.  The accessor `.loc` overloads several selection styles, but a predicate filter is such a permitted one.  Another is used on the same line to select columns, i.e. a sequence of names.  Grouping is nearly identical, other than the capitalization of the method name.  Pandas even has an `.agg()` method to which we could pass a mean function or the string `'mean'`; we just chose the shortcut.  Columns are not automatically renamed in aggregation, so we do that to match more precisely.  Instead of sorting and showing, we take the 5 smallest in a single method.  In effect, the conceptual elements are identical, and spelling varies only mildly.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Vaex

    Vaex is a Python library completely independent of Pandas, but that uses a largely similar API.  A fair amount of code will just work identically with either style of data frame, but enough will not that you cannot simply drop in one for the other.  The philosophy of Vaex is somewhat different from Pandas.  On the one hand, Vaex emphasizes lazy computation and implicit parallelism; expressions are eagerly evaluated, but with attention to not touching those portions of data that are not needed for a given operation.  This goes hand-in-hand with the mostly out-of-core operation.  Rather than read data into memory, Vaex memory maps the data on disk, only loading those parts required for an operation.

    Vaex consistently avoids making data copies, in effect expressing selections as views.  It has a concept of *expressions* and of *virtual columns*.  For example, a computation on several columns, even if assigned to a new column, does not use any significant new memory since only the functional form is stored rather than the data.  Only when that data is needed is the computation performed, and only for those rows affected.  The overall result is that Vaex can be very fast on large data sets; however, Vaex parallelizes only over multiple cores on one machine, not over clusters of machines.

    Because of its memory-mapped approach, Vaex does not really want to deal directly with CSV files internally.  Unlike serialized Feather or HDF5, which put each datum at a predictable location on disk, CSV is inherently ragged in layout on disk.  While a `.read_csv()` method will read a single file into memory, for working with a family of CSVs in a directory, you will want to convert them to a corresponding family of HDF5 files.  Fortunately, the method `.read_csv_and_convert()` does this automatically for you.  The result is that the first time you read such a collection, the conversion takes a while, but subsequent opens utilize the existing HDF5 files and open instantly (no actual read into memory, just memory maps).
    """)


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Another difference from Pandas is that Vaex data frames are *tidy* (as described at the start of this chapter).  Many operations on Pandas rely on their row index, which might even be a hierarchical index comprising multiple nested columns.  The "index," such as it is, in Vaex is simply the row number.  You can do filtering, and grouping, and sorting, and so on, but always based on regular columns.  This philosophy is shared with tibble and data.table in R, both of which reject that aspect of the older data.frame.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us remove those temporary HDF5 files for discussion of libraries other than Vaex.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us now turn to analogous data frame options within R.

    ### Data Frames in R (Tidyverse)

    In the Tidyverse, tibbles are the preferred data frame objects, and **dplyr** is an associated library for—often chained—pipelined data manipulations.  The way that dplyr achieves a fluent style is not based on chained method calls. Indeed, object-oriented programming is rarely used in R in general.  Instead, dplyr relies on the "pipe" operator (`%>%`) which treats the result of the prior expression as the first argument to the next function called.  This allows for rewriting compact but deeply nested expressions, such as the following:
    ```R
    round(exp(diff(log(x))), 1)
    ```
    In fluent style this becomes:
    ```R
    x %>%
    log() %>%
    diff() %>%
    exp() %>%
    round(1)
    ```

    First we can read in the collection of CSV files that was generated earlier.  The 2.5 million total rows in this data are still medium sized data, but the patterns in the below code could be applied to big data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The dplyr pipes into functions that filter, modify, group, and aggregate data look nearly identical to the chained methods used in other data frame libraries.  A few function names are slightly different than in other libraries, but the steps performed are identical.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Data Frames in R (data.table)

    Outside the Tidyverse, the main approach to working with tabular data in modern R is data.table.  This is a replacement for the older, but standard, R data.frame.  I do not separately discuss data.frame in this book since new code should always prefer either tibbles or data.tables.

    Unlike most other approaches to data frames, data.table does not use a fluent or chained style.  Instead, it uses an extremely compact *general form* of `DT[i, j, by]` that captures a great many of the manipulations possible.  Not every collection of operation can be expressed in a single general form, but a great many of them can.  Moreover, because data.table is able to optimize over the entire general form, it can often be significantly faster on large data sets than those libraries performing operations in a sequenced manner.

    Each element of the general form may be omitted to mean "everything."  If used, the `i` is an expression describing the rows of interest; often this `i` will consist of several clauses joined by logic connectors `&` (and), `|` (or), and `!` (not).  Row ordering may also be imposed within this expression (but not on derived columns).  For example:
    ```R
    dt[(id > 999 | date > '2020-03-01') & !(name == "Lee")]
    ```

    The column selector `j` can refer to columns, including derived columns.
    ```R
    dt[ , .(id, pay_level = round(log(salary), 1)]
    ```

    Finally, the `by` form is a grouping description that allows for calculations per row subset.  Groups can follow either categorical values or computed cuts.
    ```R
    dt[, mean(salary), cut(age, quantile(age, seq(0,100,10)))]
    ```

    Putting those forms together, we can produce the same summary as with other data frame libraries.  However, the final ordering has to be performed as a second step.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Bash for Fun

    For readers who are accustomed to performing pipelined filtering and aggregation at the command line, the piped or fluent style used by data frames will seem very familiar.  In fact, it is not difficult to replicate our example using command-line tools.  The heavy lifter here is **awk**, but the code it uses is very simple.  Conceptually, these steps exactly match those we used in data frame libraries.  The small tools that combine, using pipes, under the Unix philosophy, can naturally replicate the same basic operations used in data frames.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Jeroen Janssens wrote a delightful book entitled <u>[Data Science at the Command Line](https://www.datascienceatthecommandline.com/)</u> that is both wonderfully written and freely available online.  You should also buy the printed or ebook edition to support his work.  In this subsection, and at various places in this book, I make only small gestures in the direction of the types of techniques that book talks about in detail.

    The data frame and fluent programming style is a powerful idiom, and is especially widely used in data science.  Every one of the specific libraries I discuss are excellent choices with equivalent power.  Which fits you best is largely a matter of taste, and perhaps of what your colleagues use.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Summary

    This chapter introduced the data formats that make up the large majority of all the structured data in the world.  While I do not have hard data, exactly, on this breakdown of data volume—nor can anyone, apart perhaps, from some three letter agencies specializing in bulk data acquisition—I still feel like it is a safe assertion.  Between all the scientific data stored in HDF5 and related formats, all the business data stored in spreadsheets, all the transactional data stored in SQL databases, and everything exported from almost everywhere to CSV, this makes up almost everything a working data scientist encounters on a regular basis.

    In presenting formats, we addressed the currently leading tools for ingestion of those data sources in several languages.  The focus throughout this book will remain on Python and R, which are the main programming languages for data science.  Perhaps that will change in the future, and almost certainly some new libraries will arise for addressing this huge bulk of data in faster and more convenient ways.  Even so, most of the conceptual issues about the strengths and limits of formats—concerns largely about data types and storage artifacts—will remain for those new languages and libraries.  Only spelling will change mildly.

    An extended, but nonetheless dramatically incomplete, discussion looked at the data frame abstraction used in a great many tools.  Here again, new variations may arise, but I am confident that the general abstraction will be the primary one used in data science for several decades after this writing.  In presenting a number of slightly different libraries, I have only scratched the surface of any one of them.  In fact, even if this entire chapter was about just one of the mentioned libraries, it would be incomplete compared with those excellent books that spend their whole length discussing one particular data frame library.  Nonetheless, I hope that this introduction to thinking about data processing problems in terms of the steps of filtering, grouping, aggregation, naming, and ordering will serve readers well in their articulation of many ingestion tasks.

    One limit of the data frame abstraction that we used in reading all the formats discussed in this chapter is that none look at data streaming in any meaningful way.  For the most part, data science needs are not streaming needs, but occasionally they overlap.  If your needs lie at that particular edge, check the documentation for streaming protocols like **ActiveMQ**, **RabbitMQ**, and **Kafka** (among others); but your concern will not chiefly be in the data formats themselves, but rather in event processing, and in evolving detection of anomalies and bad data, such as is discussed in later chapters 4 and 5, and perhaps value imputation, discussed in chapter 6.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the next chapter we turn to data formats that are hierarchically organized rather than tabular.
    """)


if __name__ == "__main__":
    app.run()
