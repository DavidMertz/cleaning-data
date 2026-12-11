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
    # Cleaning Data for Effective Data Science
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > In order for something to become clean, something else must become dirty.<br/>–Imbesi's Law of the Conservation of Filth
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Doing the Other 80% of the Work
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It is something of a truism in data science, data analysis, or machine learning that most of the effort needed to achieve your actual purpose lies in cleaning your data.  The subtitle of this work alludes to a commonly assigned percentage.  A keynote speaker I listened to at a data science conference a few years ago made a joke—perhaps one already widely repeated by the time he told it—about talking with a colleague of his.  The colleague complained of data cleaning taking up half of her time, in response to which the speaker expressed astonishment that it could be so little as 50%.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Without worrying too much about assigning a precise percentage, in my experience working as a technologist and data scientist, I have found that the bulk of what I do is preparing my data for the statistical analyses, machine learning models, or nuanced visualizations that I would like to utilize it for.  Although hopeful executives, or technical managers a bit removed from the daily work, tend to have an eternal optimism that the next set of data the organization acquires will be clean and easy to work with, I have yet to find that to be true in my concrete experience.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Certainly, some data is better and some is worse.  But *all data is dirty*, at least within a very small margin of error in the tally.  Even data sets that have been published, carefully studied, and that are widely distributed as canonical examples for statistics textbooks or software libraries, generally have a moderate number of data integrity problems.  Even after our best pre-processing, a more attainable goal should be to make our data *less dirty*; making it *clean* remains unduly utopian in aspiration.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    By all means we should distinguish *data quality* from *data utility*.  These descriptions are roughly orthogonal to each other.  Data can be dirty (up to a point) but still be enormously useful.  Data can be (relatively) clean but have little purpose, or at least not be fit for purpose.  Concerns about the choice of measurements to collect, or about possible selection bias, or other methodological or scientific questions are mostly outside the scope of this book.  However, a fair number of techniques I present can *aid* in evaluating the utility of data, but there is often no mechanical method of remedying systemic issues.  For example, statistics and other analyses may reveal—or at least strongly suggest—the unreliability of a certain data field.  But the techniques in this book cannot generally automatically fix that unreliable data or collect better data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The code shown throughout this book is freely available.  However, the purpose of this book is not learning to use the particular tools used for illustration, but to understand the underlying purpose of data quality.  The concepts presented should be applicable in any programming language used for data processing and machine learning.  I hope it will be easy to adapt the techniques I show to your own favorite collection of tools and programming languages.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Types of Grime
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are roughly two families of problems we find in data sets.  Not every problem neatly divides into these families, or at least it is not always evident which side something falls on without knowing the root cause.  But in a general way we can think of structural problems in the formatting of data versus content problems in the actual values recorded.  On the structural branch a format used to encode a data set might simply "put values in the wrong place" in one way or another.  On the content side, the data format itself is correct, but implausible or wrong values have snuck in via flawed instruments, transcription errors, numeric overflows, or through other pitfalls of the recording process.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The several early chapters that discuss "data ingestion" are much more focused on structural problems in data sources, and less on numeric or content problems.  It is not always cleanly possible to separate these issues, but as a question of emphasis it makes sense for the ingestion chapters to look at structural matters, and for later chapters on anomalies, data quality, feature engineering, value imputation, and model-based cleaning to direct attention to content issues.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the case of structural problems, we almost always need manual remediation of the data.  Exactly where the bytes that make up the data go wrong can vary enormously, and usually does not follow a pattern that lends itself to a single high-level description.  Often we have a somewhat easier time with the content problems, but at the same time they are more likely to be irremediable even with manual work.  Consider this small comma-separated value (CSV) data source, describing a 6th grade class:
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ```
    Student#,Last Name,First Name,Favorite Color,Age
    1,Johnson,Mia,periwinkle,12
    2,Lopez,Liam,blue,green,13
    3,Lee,Isabella,,11
    4,Fisher,Mason,gray,-1
    5,Gupta,Olivia,9,102
    6,,Robinson,,Sophia,,blue,,12
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In a friendly way, we have a header line that indicates reasonable field names and provides a hint as to the meaning of each column.  Programmatically, we may not wish to work with the punctuation marks and spaces inside some field names, but that is a matter of tool convenience that we can address with the APIs (*application programming interfaces*; the functions and methods of a library) that data processing tools give us (perhaps by renaming them).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us think about each record in turn.  Mia Johnson, student 1, seems to have a problem-free record.  Her row has five values separated by four commas, and each data value meets our intuitive expectations about the data type and value domain.  The problems start hereafter.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Liam Lopez has too many fields in his row.  However, both columns 4 and 5 seem clearly to be in the lexicon of color names.  Perhaps a duplicate entry occurred or the compound color "blue-green" was intended.  Structurally the row has issues, but several plausible remediations suggest themselves.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Isabella Lee is perhaps no problem at all.  One of her fields is empty, meaning no favorite color is available.  But structurally, this row is perfectly fine for CSV format.  We will need to use some domain or problem knowledge to decide how to handle the missing value.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Mason Fisher is perhaps similar to Isabella.  The recorded age of -1 makes no sense in the nature of "age" as a data field, at least as we usually understand it (but maybe the encoding intends something different).  On the other hand, -1 is one of several placeholder values used very commonly to represent missing data.  We need to know our specific problem to know whether we can process the data with a missing age, but many times we can handle that.  However, we still need to be careful not to treat the -1 as a plain value; for example, the mean, minimum, or standard deviation of ages might be thrown off by that.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Olivia Gupta starts to present a trickier problem.  Structurally her row looks perfect.  But '9' is probably not a string in our lexicon of color names.  And under our understanding of the data concerning a 6th grade class, we don't expect 102 year old students to be in it.  To solve this row, we really need to know more about the collection procedure and the intention of the data.  Perhaps a separate mapping of numbers to colors exists somewhere.  Perhaps an age of 12 was mistranscribed as 102; but also perhaps a 102 year old serves as a teaching assistant in this class and not only students are recorded.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Sophia Robinson returns us to what looks like an obvious structural error.  The row, upon visual inspection, contains perfectly good and plausible values, but they are separated by duplicate commas.  Somehow, persumably, a mechanical error resulted in the line being formatted wrongly.  However, most high-level tools are likely to choke on the row in an uninformative way, and we will probably need to remediate the issue more manually.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We have a pretty good idea what to do with these six rows of data, and even re-entering them from scratch would not be difficult.  If we had a million rows instead, the difficulty would grow greatly, and would require considerable effort before we arrived at usable data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Nomenclature
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this book I will use the terms *feature*, *field*, *measurement*, *column*, and occasionally *variable* more-or-less interchangeably.  Likewise, the terms *row*, *record*, *observation*, and *sample* are also near synonyms.  *Tuple* is used for the same concept when discussing databases (especially academically). In different academic or business fields, different ones of these terms are more prominent; and likewise different software tools choose among these.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Conceptually, most data can be thought of as a number of occasions on which we measure various attributes of a common underlying *thing*.  In most tools, it is usually convenient to put these observations/samples each in a row; and correspondingly to store each of the measurements/features/fields pertaining to that thing in a column containing corresponding data for other comparable *things*.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Inasmuch as I vary the use of these roughly equivalent terms, it is simply better to fit with the domain under discussion and to make readers familiar with all the terms, which they are likely to encounter in various places for a similar intention.  The choice among near synonyms is also guided by the predominant use within the particular tool, library, or programming community that is currently being discussed.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In many cases, a general concept has a strong overlap with the particular name a tool or library uses to implement or express that concept.  Where relevant, I attempt to use the small typographic distinctions in the names to indicate focus.  For example, I discuss *data frames* as a general paradigm for manipulating data, but refer to *DataFrame* when discussing Pandas or other libraries that use that spelling for the specific class used.  Likewise, R's *data.frame* object is a specific implementation of the paradigm, and capitalization and punctuation will be adjusted for context.  Similarly, in generically discussing a collection of associated data, I describe that as a *data set*; but when discussing the specific array-like object in HDF5, I use the spelling *dataset*.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Typography
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As with most programming books, code literals will be set in a `fixed width` font, whether as excerpts inline or as blocks of code between paragraphs.  For example, a code snippet, often a name, will appear as `sklearn.pipeline.Pipeline`.  As a block, it would appear as:

    ```python
    scaler = sklearn.preprocessing.RobustScaler()
    scaler.fit(X)
    X_scaled = scaler.transform(X_train)
    ```

    Names of software libraries and tools will be shown in **boldface** on first, or early, mention, but generally in the default typeface as common nouns elsewhere.  Where a name is used infrequently or special attention is drawn to its use in nearby discussion, the boldface may be repeated.  *Italics* are used in places in the main text simply for emphasis of words or clauses in prose.  Usually a term that is used in a special or distinctive sense within data science is italicized on first, and sometimes subsequent, use.  Such terms are also defined in the Glossary.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The names of software tools and libraries is a bit of a challenge to orthography (i.e. spelling).  Capitalization, or lack thereof, is often used in a stylized way, and moreover sometimes these bits of software are rendered differently in different contexts.  For example **Python** is a good proper name for a programming language, but the actual executable that launches a Python script is `python` in lower case.  Tools or libraries that will usually be typed in literal form, at a command line or as a name in code, will be set in fixed width.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Still other tools have both an informal and a literal name.  For example **scikit-learn** is stylized in lowercase, but is not the actual imported name of the library, which is `sklearn`.  Moreover, the informal name would look out of place when referring to subpackages such as `sklearn.preprocessing`.  In general, the names of software libraries are actually pretty intuitive, but the Glossary lists the name variants used in slightly different contexts in this book.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Taxonomy
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Throughout this book, but especially in the first few chapters, I mention a large number of software tools and libraries that you might encounter in your work as a data scientist, developer, data analyst, or in another job title.  The examples in the code of this book only use a relatively small fraction of those tools, mostly Python, and R, and a few libraries for those languages.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are a much larger number of tools which you are fairly likely to encounter, and to need to use during your work.  While this book does not specifically attempt to *document* the tools themselves, not even those tools that occur in many examples, I think it is valuable for readers to understand the general role of tools they may require in their specific tasks.  When mentioning tools, I try to provide a general conceptual framework for what *kind* of thing that tool is, and point in the direction of the section or chapter that discusses purposes and tools most similar to it.  You most certainly do not need to be familiar with any large number of the tools mentioned—potentially with none of them at all, not even the main programming languages used in examples.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The main lesson is "Don't Panic!", as Douglas Adams famously admonishes.  You do not need to learn any specific tool discussed, but neither is any something you *cannot* learn when you need to or wish to.  The Glossary of this book provides brief comments and definitions of terms and names used throughout this book, as well.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Included Code
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this book, I will primarily use Python and associated tools, such as **Polars**, **sklearn.preprocessing**, and **scipy.stats**, to solve the data cleaning problems presented.  **R**, and its **Tidyverse** tools, will often be shown as code alternatives.  Some code samples will simply use **bash** and the many text/data command-line processing tools available. Examples from other programming languages are occasionally mentioned, where relevant.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Quite a few additional libraries and tools are mentioned throughout this text, either only to introduce them briefly or even only to indicate they exist.  Depending on your specific workplace, codebase, and colleagues, you may need to use some or all of these, even if they are not the main tools shown in this book.  The Glossary describes (almost) all libraries mentioned, with brief descriptions of their purpose.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    All of the code in this book is released to the Public Domain, or as Creative Commons [CC0](https://creativecommons.org/share-your-work/public-domain/cc0/) if your jurisdiction lacks a clear mechanism for placing content in the Public Domain.  The URL https://www.gnosis.cx/cleaning/ contains the code directly printed in this book, and small modules or libraries supporting the techniques demonstrated, under the same terms. All of the data sets utilized are provided at the same location.  Some data sets may have different license terms, but only ones with reasonably open terms for use and modification are utilized.  Because data sets are often large, this book will only reproduce directly very small data sets; I will often show a few representative sections of larger data in the text.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Running the Book
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This book is itself written using [Marimo notebooks](https://marimo.io/).  This manner of creation allows for (almost) all the code within the book to be actively run before publication.  The repository given above provides instructions and configuration files for creating a similar working environment.  Code samples shown will usually be accompanied by the actual output of running them.  For example, Python code:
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
    Likewise in this configuration, I can run R code equally well.  At times the code samples will show data being transferred between the R and Python kernels.
    """)


@app.cell
def _(R, df):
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
    The code in this book was run using the following versions of the main programming languages used (Python and R).  Other tools like bash, shell utilities, or Scala in one section, are also used, but the first two are very stable across versions and should not vary in behavior.  The large majority of the code shown will work at least a few versions back for the main languages; most likely the code will continue to work for several versions forward (but the future is unwritten).  Specific libraries used, and the number touched on is numerous, may possibly change behaviors.
    """)


@app.cell
def _():
    import sys
    sys.version


@app.cell
def _(R):
    # The original Jupyter cell was an %%R magic cell, `%%R` + `R.version.string`.
    R("R.version.string")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Using this Book
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > Slovenliness is no part of data science... cleanliness is indeed
    > next to godliness.<br/>–c.f. John Wesley
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This book is intended to be suitable for use either by a self-directed reader or in more structured academic, training, or certification courses.  Each chapter is accompanied by exercises at the bottom that ask readers or students to complete tasks related to what they just learned in the preceding material.  The book repository contains additional discussion of some exercises, but will avoid presenting explicit solutions for mere copy-paste.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Instructors are encouraged to contact the author if they wish to plan course material around this book.  Under a consulting arrangement, I am happy to provide solution code, suggestions on use of the exercises and other content, and so on.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The data sets and supporting materials for this book are available at the repository described above, and will be needed to engage fully with some of the more open ended problems presented.  These extra materials will allow more interactive use of the book, and accompanying materials, than reading only would allow.  However, sufficient explanation to understand the content based on the written material only will also be provided in the text.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Throughout this book I am *strongly opinionated* about a number of technical questions.  I do not believe it will be difficult to distinguish my opinions from the *mere facts* I also present.  I have worked in this area for a number of years, and I hope to share with readers the conclusions I have reached.  Of course, even book authors are fallible beings, and if you decide to disagree with claims I make, I hope and wish that you will gain great benefit both from what you learn anew and what you are able to reformulate in strengthening your own opinions and conclusions.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This book does not use heavy mathematics or statistics, but there are references to concepts therein from time to time.  Some concepts are described briefly in the *Glossary*.  Readers who want to brush up on these concepts might consider these books:

    * <a href="https://greenteapress.com/thinkstats2/thinkstats2.pdf"><u>Think Stats: Exploratory Data Analysis in Python</u></a>, Allen B. Downey, 2014 (O'Reilly Media; available both in free PDF and HTML versions, and as a printed book).
    * <u>All of Statistics: A Concise Course in Statistical Inference</u>, Larry Wasserman, 2004 (Springer).

    This book is also not focused on the *ethics of data visualization*, but I have tried to be conscientious in using plots, which I use throughout the text.  Good texts that considers these issues include:

    * <a href="https://socviz.co/index.html"><u>Data Visualization: A practical introduction</u></a>, Kieran Healy, 2018 (Princeton University Press; a non-final draft is available free online).
    * <a href="https://www.edwardtufte.com/tufte/books_be"><u>The Visual Display of Quantitative Information</u></a>, Edward Tufte, 2001 (Graphics Press; all four of Tufte's visualization books are canonical in the field).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Data Hygiene
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Throughout this book, I show you a variety of ways to modify data sets from the original versions you receive.  Sometimes these transformations are between data formats or in-memory representations. At other times we impute, massage, sample, aggregate, or collate data.  Every time some transformation is made on data, we bring in certain assumptions or goals of our own; these may well be—and ideally *should* be—well motivated by task purpose or numeric and statistical analysis. However, they remain assumptions that could be wrong.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It is crucial to good practice of data science to *version* data sets as we work with them.  When we draw some conclusion, or even simply when we prepare for the next transformation step, it is important to indicate which version of the data this action is based on.  There are several different ways in which data sets may be versioned.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If a data set is of moderate size, and if the transformations made are not themselves greatly time consuming, versioning within program flow is a good choice.  For example, in Python-like pseudo-code:

    ```python
    data1 = read_format(raw_data)
    data2 = transformation_1(data1)
    data3 = transformation_2(data2)
    # ... etc ...
    ```

    When you use any version, anywhere else in a large program, it is clear from the variable name (or lookup key, etc.) which version is involved, and problems can be more easily diagnosed.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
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
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For transformations that you wish to persist longer than the run of a single program, use of version control systems (VCS) is highly desirable.  Most VCSs allow a concept of a *branch* where different versions of files can be maintained in parallel.  If available, use of this capability is often desirable.  Even if your data set versions are strictly linear, it is possible to revert to a particular earlier version if necessary.  Using accurate and descriptive commit messages is a great benefit to data versioning.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Most VCSs are intelligent about storing as few bytes as possible to describe changes.  It is often possible for them to calculate a "minimal change set" to describe a transformation rather than simply storing an entirely new near-copy for each version.  Whether or not your VCS does this with the formats you work with, data integrity and data provenance should be a more prominent concern than the potential need to allocate more disk space.  Of late, Git is the most popular VCS; but the advice here can equally be followed using Apache Subversion, Mercurial, Perforce, Microsoft Visual SourceSafe, IBM Rational ClearCase, or any other modern VCS. Indeed, an older system like Concurrent Versions System (CVS) suffices for this purpose.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercises
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    None of the exercises throughout this book depend on using any specific programming language.  In the discussion, Python is used most frequently, followed by R, with occaional use of other programming languages.  But all exercises simply present one or more data sets and ask you to perform some task with that.  Achieving those goals using the programming language of your choice is wonderful (subject to any constraints your instructor may provide if this book is used in formal pedagogy).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The toy tabular data on students given as an example is available at:

    > https://www.gnosis.cx/cleaning/students.csv

    For this exercise, create a cleaned up version of the data following the assumptions illustrated in the code samples shown.  Use your favorite programming language and tools, but the goal has these elements:

    * Consistent doubled commas should be read as a single delimiter.
    * Missing data in the *Favorite Color* field should be substituted with the string `<missing>`.
    * Student ages should be between 9 and 14, and all other values are considered missing data.
    * Some colors are numerically coded, but should be unaliased.  The mapping is:

    | Number | Color    | Number | Color
    |:------:|:---------|:------:|----------
    | 1      | beige    | 6      | alabaster
    | 2      | eggshell | 7      | sandcastle
    | 3      | seafoam  | 8      | chartreuse
    | 4      | mint     | 9      | sepia
    | 5      | cream    | 10     | lemon

    Using the small test data set is a good way to test your code.  But try also manually adding more rows with similar, or different, problems in them, and see how well your code produces a reasonable result.  We have not discussed tools to accomplish this exercise yet, although you likely have used a programming language capable of solving it.  Try to solve it now, but you can come back to this after later chapters if you prefer.
    """)


if __name__ == "__main__":
    app.run()
