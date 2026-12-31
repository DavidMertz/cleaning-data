import marimo

__generated_with = "0.26.1"
app = marimo.App(sql_output="polars")


@app.cell(hide_code=True)
def _():
    # Hidden cell
    import marimo as mo
    from src.setup import R, bash

    return R, bash, mo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Making Data Useful

    ## Preparing Your Data for Analytics, Machine Learning, and Retrieval Augmented Generation in LLMs
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## About this Book

    This text is an update and revision of my earlier title, _Cleaning Data for Effective Data Science_ (ISBN: 978-1801071291, 2021).  Most of the organization and structure is retained from that book.  I have updated the code examples to be current and canonical at time of writing; as well, I have added considerations of the widespread use of LLMs in programming and data science.  An appendix and some new sections discuss use of AI coding assistants, and similar tools, for specific tasks.

    The code shown throughout this book is freely available.  However, the purpose of this book is not learning to use the particular tools used for illustration, but to understand the underlying purpose of data quality.  The concepts presented should be applicable in any programming language used for data processing and machine learning.  I hope it will be easy to adapt the techniques I show to your own favorite collection of tools and programming languages.

    Throughout this book I am *strongly opinionated* about a number of technical questions.  I do not believe it will be difficult to distinguish my opinions from the *mere facts* I also present.  I have worked in this area for a number of years, and I hope to share with readers the conclusions I have reached.  Of course, even book authors are fallible beings, and if you decide to disagree with claims I make, I hope and wish that you will gain great benefit both from what you learn anew and what you are able to reformulate in strengthening your own opinions and conclusions.

    This book does not use heavy mathematics or statistics, but there are references to concepts therein from time to time.  Some concepts are described briefly in the *Glossary*.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### AI Disclosure

    I think that in this world of AI tools we now live in, it is important to describe and disclose the use of AI in the creation of works, this book included. All the prose in this book was written by its human author alone (but with contributed suggestions from human technical reviewers, technical editors, and copy editors).  

    AI tools were used in some of the mechanical refactoring involved in creation of this book, and to a limited degree in code generation.  For example, I asked an AI to help with the conversion of the Jupyter notebooks used for the previous book into the Marimo notebooks used in this current book (albeit, most of that was done by the tooling in Marimo itself).  I also asked AI to suggest Polars equivalents to a number of code cells that originally used Pandas; but in all cases, I have reviewed and tweaked that Polars code before it reaches readers. For other tasks that I have considered to be *mechanical* automations, I have likewised utilized such tooling.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Tool Versions
    The versions of the most important tools and programming languages used in this book are shown below.
    """)


@app.cell
def _():
    import sys
    sys.version


@app.cell
def _():
    import polars as pl
    pl.__version__


@app.cell
def _(R):
    R("R.version.string")


@app.cell
def _():
    import duckdb
    duckdb.__version__


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Doing the Other 80% of the Work

    It is a truism of data science, data analysis, or machine learning, that most of the effort needed to achieve your actual purpose lies in cleaning your data. A familiar joke among data scienties is of a colleague complaining of data cleaning taking up half of her time. We reply with astonishment at how it could be so little as 50%.

    In my experience working as a technologist and data scientist, I have found that the bulk of what I do is preparing my data for the statistical analyses, machine learning models, or nuanced visualizations.  As with other technologists, using LLMs and coding assistants has become an increasingly important element of my workflows, but while they have sped up many tasks, they have not substantially changed this breakdown of needed efforts.

    The particular term "data scientist" has become somewhat less prevalent over the last five or ten years, and it has probably shifted in meaning some.  For this book, let's just take the description as naming anyone who analyzes data sets—especially large data sets—in ways that demand that we create reproducible, interpretable, and useful conclusions.  Sometimes these conclusions are expressed as statistics and tables, sometimes as graphs and presentations, and sometimes as inputs to software systems that rely on them.

    Hopeful executives, and technical managers a bit removed from our daily work, tend to have an eternal optimism that the next set of data the organization acquires will be clean and easy to work with, I have yet to find that to be true in my concrete experience.

    Certainly, some data is better and some is worse.  But *all data is dirty*, at least within a very small margin of error in the tally.  Even data sets that have been published, carefully studied, and that are widely distributed as canonical examples for statistics textbooks or software libraries, generally have a moderate number of data integrity problems.  Even after our best pre-processing, a more attainable goal should be to make our data *less dirty*; making it *clean* remains unduly utopian in aspiration.

    By all means we should distinguish *data quality* from *data utility*.  These descriptions are roughly orthogonal to each other.  Data can be dirty (up to a point) but still be enormously useful.  Data can be (relatively) clean but have little purpose, or at least not be fit for purpose.  Concerns about the choice of measurements to collect, or about possible selection bias, or other methodological or scientific questions are mostly outside the scope of this book.  However, a fair number of techniques I present can *aid* in evaluating the utility of data, but there is often no mechanical method of remedying systemic issues.  For example, statistics and other analyses may reveal—or at least strongly suggest—the unreliability of a certain data field.  But the techniques in this book cannot generally automatically fix that unreliable data or collect better data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The Double-Edged Advent of AI

    AI coding assistants and other LLM-based tools are widely used by data scientists, code developers, project managers, scientific researchers, and in other roles concerned with analyzing and working with data.  In many contexts, these tools can provide large benefits towards fulfilling our purposes.  For example, creating programming code using _agents_ is often much quicker than writing the equivalent code by hand, and very often the code so produced is of good quality.

    One of the core attributes of LLM outputs is that they are _non-deterministic_. Asking the exact same question of a tool multiple times can produce entirely different answers. Very commonly, that answer is also affected in non-obvious ways by the conversation thread to which the question belongs.  In contrast, within data science and its adjacent areas, producing _reproducible_ summaries and conclusions is usually at the heart of our concerns.  A tension exists here.

    A limitation of LLMs, used for data analysis, is that _context windows_ are far smaller than are many data sets we work with.  Even with sizes often growing from 250,000 to 1 million, or even 2 million, tokens of context, that pales in comparison with data having billions of measurements.  In practice, what LLM systems actually do is write and execute code—whether as managed by _harnesses_ or via MCP (Model Context Protocol) calls to external tools—and that code generates more manageable summaries or selections from the large data sets.  From there, LLMs can often produce quite reasonable and useful textual descriptions of what's going on inside a data set.

    When you work with LLM-based tools in this manner, you must remain cautious about the results shown to you.  It is extemely common for these systems to produce answers that have the right "shape" but that subtly ask the wrong questions.  Of course, colleagues and collaborators can also make mistakes. In either case, _checking the work_ is crucial.

    Where AI coding assistants can be very useful to data science, broadly construed, is specifically in producing _code_.  In most tools, you can request a display of exactly that summarization and extraction code that the tool generates.  You can use your human reasoning and knowledge to validate the actions of this code, to adjust it where it does not quite match your purpose, and to save that code into projects and processes that you will run, repeatedly and repeatably, over time.  Moreover, the code the LLMs will generate is usually in Python, as are most of the example in this book.  These tools can be coaxed into generating their code operations in other languages, of course, and that may be appropriate if your workflow relies primarily on some other programming language.

    Another element of work with data is _exploratory data science_.  Programming notebooks have long been core tools that allow us to try out various approaches on an ad hoc basis. Perhaps we create, then evaluate, then discard some particular filtering step or data visualization.  Once we find what serves our purpose, we can keep and reuse the code.  Using AI tools for a similar purpose is entirely reasonable; in fact, it is useful to think of AI-aware editors, or CLI coding tools, or development environments using agents, in much the same way we have historically used notebooks. Explore. Evaluate. Discard. Then keep what is useful to reproducible flows.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Types of Grime

    We find (at least) two families of problems in data sets.  Not every problem neatly divides into these, or at least it is not always evident which side something falls on without knowing the root cause.  In a general way we can think of structural problems in the formatting of data versus content problems in the actual values recorded.  On the structural branch a format used to encode a data set might simply "put values in the wrong place" in one way or another.  On the content side, the data format itself is correct, but implausible or wrong values have snuck in via flawed instruments, transcription errors, numeric overflows, or through other pitfalls of the recording process.

    The several early chapters that discuss "data ingestion" are more focused on structural problems in data sources, and less on numeric or content problems.  It is not always cleanly possible to separate these issues, but as a question of emphasis it makes sense for the ingestion chapters to look at structural matters, and for later chapters on anomalies, data quality, feature engineering, value imputation, and model-based cleaning to direct attention to content issues.

    In the case of structural problems, we almost always need manual remediation of the data. Exactly where the bytes that make up the data go wrong can vary enormously, and usually does not follow a pattern that lends itself to a single high-level description. At times though, AI tools can be useful in identifying or fixing these kinds of errors.

    Often we have a somewhat easier time with the content problems, but they are more likely to be irremediable even with manual work.  Consider this small comma-separated value (CSV) data source, describing a 6th grade class:

    ```
    Student#,Last Name,First Name,Favorite Color,Age
    1,Johnson,Mia,periwinkle,12
    2,Lopez,Liam,blue,green,13
    3,Lee,Isabella,,11
    4,Fisher,Mason,gray,-1
    5,Gupta,Olivia,9,102
    6,,Robinson,,Sophia,,blue,,12
    ```

    We have a header line that indicates reasonable field names and provides a hint as to the meaning of each column.  Programmatically, we may not wish to work with the punctuation marks and spaces inside some field names, but that is a matter of tool convenience that we can address with the APIs (application programming interfaces; the functions and methods of a library) that data processing tools give us (perhaps by renaming them).

    Let us think about each record in turn.  Mia Johnson, student 1, seems to have a problem-free record.  Her row has five values separated by four commas, and each data value meets our intuitive expectations about the data type and value domain.  The problems start hereafter.

    Liam Lopez has too many fields in his row.  However, both columns 4 and 5 seem clearly to be in the lexicon of color names.  Perhaps a duplicate entry occurred or the compound color "blue-green" was intended.  Structurally the row has issues, but several plausible remediations suggest themselves.

    Isabella Lee is perhaps no problem at all.  One of her fields is empty, meaning no favorite color is available.  But structurally, this row is perfectly fine for CSV format.  We will need to use some domain or problem knowledge to decide how to handle the missing value.

    Mason Fisher is perhaps similar to Isabella.  The recorded age of -1 makes no sense in the nature of "age" as a data field, at least as we usually understand it (but maybe the encoding intends something different).  On the other hand, -1 is one of several placeholder values used very commonly to represent missing data.  We need to know our specific problem to know whether we can process the data with a missing age. Sentinels/placeholders are commonly used, but we need to be careful not to treat the -1 as a plain value. For example, the mean, minimum, or standard deviation of ages might be thrown off by that.

    Olivia Gupta starts to present a trickier problem.  Structurally her row looks perfect.  But '9' is probably not a string in our lexicon of color names.  And under our understanding of the data concerning a 6th grade class, we don't expect 102 year old students to be in it.  To solve this row, we really need to know more about the collection procedure and the intention of the data.  Perhaps a separate mapping of numbers to colors exists somewhere.  Perhaps an age of 12 was mistranscribed as 102; but also perhaps a 102 year old serves as a teaching assistant in this class and not only students are recorded.

    Sophia Robinson returns us to what looks like an obvious structural error.  The row, upon visual inspection, contains perfectly good and plausible values, but they are separated by duplicate commas.  Somehow, persumably, a mechanical error resulted in the line being formatted wrongly.  However, most high-level tools are likely to choke on the row in an uninformative way, and we will probably need to remediate the issue more manually.

    We have a pretty good idea what to do with these six rows of data, and even re-entering them from scratch would not be difficult.  If we had a million rows instead, the difficulty would grow greatly, and would require considerable effort before we arrived at usable data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Nomenclature

    In this book I will use the terms *feature*, *field*, *measurement*, *column*, and occasionally *variable* more-or-less interchangeably.  Likewise, the terms *row*, *record*, *observation*, and *sample* are also near synonyms.  *Tuple* is used for the same concept when discussing databases (especially academically). In different academic or business fields, varying terms are more prominent. Likewise different software tools choose among these differently.

    Conceptually, most data can be thought of as a number of occasions on which we measure various attributes of a common underlying *thing*.  In most tools, it is usually convenient to put these observations/samples each in a row; and correspondingly to store each of the measurements/features/fields pertaining to that thing in a column containing corresponding data for other comparable *things*.

    Inasmuch as I vary the use of these roughly equivalent terms, it is simply better to fit with the domain under discussion and to make readers familiar with all the terms, which they are likely to encounter in various places for a similar intention.  The choice among near synonyms is also guided by the predominant use within the particular tool, library, or programming community that is being discussed in a section.

    In many cases, a general concept has a strong overlap with the particular name a tool or library uses to implement or express that concept.  Where relevant, I attempt to use the small typographic distinctions in the names to indicate focus.  For example, I discuss *data frames* as a general paradigm for manipulating data, but refer to *DataFrame* when discussing Polars, Pandas or other libraries that use that spelling for the specific class used.  Likewise, R's *data.frame* object is a specific implementation of the paradigm, and capitalization and punctuation will be adjusted for context.  Similarly, in generically discussing a collection of associated data, I describe that as a *data set*; but when discussing the specific array-like object in HDF5, I use the spelling *dataset*.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Typography

    As with most programming books, code literals will be set in a `fixed width` font, whether as excerpts inline or as blocks of code between paragraphs.  For example, in a code snippet, often a name, will appear as `sklearn.pipeline.Pipeline`.  As a block, it would appear as:

    ```python
    scaler = sklearn.preprocessing.RobustScaler()
    scaler.fit(X)
    X_scaled = scaler.transform(X_train)
    ```

    Names of software libraries and tools will be shown in **boldface** on first, or early, mention, but generally in the default typeface as common nouns elsewhere.  Where a name is used infrequently or special attention is drawn to its use in nearby discussion, the boldface may be repeated.  *Italics* are used in places in the main text simply for emphasis of words or clauses in prose.  Usually a term that is used in a special or distinctive sense within data science is italicized on first, and sometimes subsequent, use.  Such terms are also defined in the Glossary.

    The names of software tools and libraries is a bit of a challenge to orthography (i.e. spelling).  Capitalization, or lack thereof, is often used in a stylized way, and moreover sometimes these bits of software are rendered differently in different contexts.  For example **Python** is a good proper name for a programming language, but the actual executable that launches a Python script is `python` in lower case.  Tools or libraries that will usually be typed in literal form, at a command line or as a name in code, will be set in fixed width.

    Still other tools have both an informal and a literal name.  For example **scikit-learn** is stylized in lowercase, but is not the actual imported name of the library, which is `sklearn`.  Moreover, the informal name would look out of place when referring to subpackages such as `sklearn.preprocessing`.  In general, the names of software libraries are actually pretty intuitive, but the Glossary lists the name variants used in slightly different contexts in this book.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Taxonomy

    Throughout this book, but especially in the first few chapters, I mention a large number of software tools and libraries that you might encounter in your work as a data scientist, developer, data analyst, or in another job title.  The examples in the code of this book only use a relatively small fraction of those tools, mostly Python, and R, and a few libraries for those languages.

    There are a much larger number of tools which you are fairly likely to encounter, and need to use during your work.  While this book does not specifically attempt to *document* the tools themselves, not even those tools that occur in many examples, I think it is valuable for readers to understand the general role of the tools they require in their specific tasks.  When mentioning tools, I try to provide a general conceptual framework for what *kind* of thing that tool is, and point in the direction of the section or chapter that discusses tools most similar to it.  You do not need to be familiar with any large number of the tools mentioned to read this book—potentially with none of them at all—not even the main programming languages used in examples.

    The main lesson is "Don't Panic!", as Douglas Adams famously admonishes.  You do not need to learn any specific tool discussed, but neither is any something you *cannot* learn when you need to or wish to.  The Glossary of this book provides brief comments and definitions of terms and names used throughout this book, as well.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Included Code

    In this book, I will primarily use Python and associated tools, such as **Polars**, **DuckDB**, **sklearn.preprocessing**, and **scipy.stats**, to solve the data cleaning problems presented.  **R**, and its **Tidyverse** tools, will often be shown as code alternatives.  Some code samples will simply use **bash** and the many text/data command-line processing tools available. Examples from other programming languages are occasionally mentioned, where relevant.

    I deliberately switch among tools rather often in the text.  Given the reality that most readers will also be users of AI coding tools, you can easily ask these tools to reformulate operations in whichever language and tool you prefer.  I'd like readers to become familiar with a variety of different ways of expressing equivalent ideas across tools and languages.  Don't get hung up on a particular API or syntax; _think about_ the concepts being explained.

    Quite a few additional libraries and tools are mentioned throughout this text, either only to introduce them briefly or even only to indicate they exist.  Depending on your specific workplace, codebase, and colleagues, you may need to use some or all of these, even if they are not the main tools shown in this book.  The Glossary describes (almost) all libraries mentioned, with brief descriptions of their purpose.

    All of the code in this book is released to the Public Domain, or as Creative Commons [CC0](https://creativecommons.org/share-your-work/public-domain/cc0/) if your jurisdiction lacks a clear mechanism for placing content in the Public Domain.  The URL https://www.gnosis.cx/making/ contains the code directly printed in this book, and small modules or libraries supporting the techniques demonstrated, under the same terms. All of the data sets utilized are provided at the same location.  Some data sets may have different license terms, but only ones with reasonably open terms for use and modification are utilized.  Because data sets are often large, this book will only reproduce directly small data sets; I will often show a few representative sections of larger data in the text.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Running the Book

    This book is itself written using [Marimo notebooks](https://marimo.io/).  This manner of creation allows for (almost) all the code within the book to be actively run before publication.   Code samples shown will usually be accompanied by the actual output of running them.  For example, Python code:
    """)


@app.cell
def _():
    from src.intro_students import raw, df
    print(raw)
    return (df,)


@app.cell
def _(df):
    print(df)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Within these notebooks, we run R code via a wrapper. Shared data between R and Python uses a local temporary file behind the scenes.
    """)


@app.cell
def _(R, df):
    # Send data from Python to R
    R(
        """
        library('tibble')
        # Select and rename columns
        tibble(First=cleaned$First_Name,
               Last=cleaned$Last_Name,
               Age=cleaned$Age)
        """,
        cleaned=df,
    )


@app.cell
def _(R, df):
    # Return data from R to Python as a polars DataFrame
    data = R(
        """
        # Create a data frame with Student and Score
        result <- data.frame(
            Student = cleaned$First_Name,
            Score = c(95, 87, 92, 78)
        )
        # Add a Grade column
        result$Grade <- ifelse(result$Score >= 90, "A",
                          ifelse(result$Score >= 80, "B",
                          ifelse(result$Score >= 70, "C", "D")))
        """,
        cleaned=df,
    )
    # data is now a dict containing a polars DataFrames
    print(data)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Command-line tools will sometimes be demonstrated within code cells by making external subprocess calls.
    """)


@app.cell
def _(bash):
    bash(
        """
        sed s/,,/,/g data/students.csv |
        cut -f2,3 -d, |
        tail -n +2 |
        tr , ' ' |
        sort
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Data Hygiene

    Throughout this book, I show you a variety of ways to modify data sets from the original versions you receive.  Sometimes these transformations are between data formats or in-memory representations. At other times we impute, massage, sample, aggregate, or collate data.  Every time some transformation is made on data, we bring in certain assumptions or goals of our own; these may well be—and ideally *should* be—well motivated by task purpose or numeric and statistical analysis. However, they remain assumptions that could be wrong.

    It is crucial to good practice of data science to *version* data sets as we work with them.  When we draw some conclusion, or even simply when we prepare for the next transformation step, it is important to indicate which version of the data this action is based on.  There are several different ways in which data sets may be versioned.

    If a data set is of moderate size, and if the transformations made are not themselves greatly time consuming, versioning within program flow is a good choice.  For example, in Python-like pseudo-code:

    ```python
    data1 = read_format(raw_data)
    data2 = transformation_1(data1)
    data3 = transformation_2(data2)
    # ... etc ...
    ```

    When you use any version, anywhere else in a large program, it is clear from the variable name (or lookup key, etc.) which version is involved, and problems can be more easily diagnosed.

    If a data set is somewhat larger in size—to the point where keeping a number of near-copies in memory is a resource constraint—it is possible instead to track changes simply as metadata on the working data set.  This does not allow simultaneous access to multiple versions in code, but is still very useful for debugging and analysis.  Again, in pseudo-code:

    ```python
    data = Annotated(read_format(raw_data))
    inplace_transform_1(data)
    data.version = "Transformed by step 1"
    # ... actions on data ...
    inplace_transform_2(data)
    data.version = "Transformed by step 2"
    # ... etc ...
    ```

    At any part of an overall program, you can at least verify the version (or other metadata) associated with the data set.

    For transformations that you wish to persist longer than the run of a single program, use of version control systems (VCS), such as git, is highly desirable.  Most VCSs allow a concept of a *branch* where different versions of files can be maintained in parallel.  If available, use of this capability is often desirable.  Even if your data set versions are strictly linear, it is possible to revert to a particular earlier version if necessary.  Using accurate and descriptive commit messages is a great benefit to data versioning.
    """)


if __name__ == "__main__":
    app.run()
