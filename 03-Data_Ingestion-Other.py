import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    from src.setup import R, bash

    return R, bash, mo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Data Ingestion - Repurposing Data Sources
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > All language is but a poor translation.<br/>–Franz Kafka
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Sometimes data lives in formats that take extra work to ingest.  For common and explicitly data-oriented formats, common libraries already have readers built into them.  Data frame libraries, for example, read a huge number of different file types.  At worst, slightly less common formats have their own more specialized libraries that provide a relatively straightforward path between the original format and the general purpose data processing library you wish to use.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A greater difficulty often arises because a given format is not *per se* a data format, but exists for a different purpose.  Nonetheless, often there is data somehow embedded or encoded in the format that we would like to utilize.  For example, web pages are generally designed for human readers and rendered by web browsers with "quirks modes" that deal with not-quite-HTML, as is often needed.  Portable Document Format (PDF) documents are similar in having intended human readers in mind, and yet also often containing tabular or other data that we would like to process as data scientists. Of course, in both cases, we would rather have the data itself in some separate, easily ingestible, format; but reality does not always live up to our hopes.  Image formats likewise are intended for presentation of pictures to humans; but we sometimes wish to characterize or analyze collections of images in some data science or machine learning manner.  There *is* a bit of a difference between Hypertext Markup Language (HTML) and PDF on one hand, and images on the other hand.  With the former, we hope to find tables or numeric lists that are incidentally embedded inside a textual document.  With the images, we are interested in the format itself as data: what is the pattern of pixel values and what does that tell us about characteristics of the image as such?
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Still other formats are indeed intended as data formats, but they are unusual enough that common readers for the formats will not be available.  Generally, custom text formats are manageable, especially if you have some documentation of what the rules of the format are.  Custom binary formats are usually more work, but possible to decode if the need is sufficiently pressing and other encodings do not exist.  Mostly such custom formats are legacy in some way, and a one-time conversion to more widely used formats is the best process.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---

    Before we get to the sections of this chapter, let us run our standard setup code.
    """)


@app.cell
def _():
    import os
    from glob import glob
    import warnings
    from contextlib import contextmanager
    from pprint import pprint

    import numpy as np
    import pandas as pd

    # magic command not supported in marimo; please file an issue to add support
    # %load_ext rpy2.ipython

    # Do not display warnings (as the v1 setup module did)
    warnings.simplefilter('ignore')

    @contextmanager
    def show_more_rows(new=2**31 - 1):
        "Temporarily show more rows of large DataFrames (v1 setup utility)"
        old_max = pd.options.display.max_rows
        old_min = pd.options.display.min_rows
        try:
            pd.set_option("display.max_rows", new)
            pd.set_option('display.min_rows', new)
            yield old_max
        finally:
            pd.options.display.max_rows = old_max
            pd.options.display.min_rows = old_min

    return (glob, np, os, pd, pprint, show_more_rows)


@app.cell
def _(R):
    R(r"""
library(imager)
library(tidyverse)
library(rvest)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Web Scraping
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > Important letters which contain no errors will develop errors in the mail.<br/>–Anonymous
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Concepts**:

    * HTML tables
    * Non-tabular data
    * Command-line scraping
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A great deal of interesting data lives on web pages, and often, unfortunately, we do not have access to the same data in more structured data formats.  In the best cases, the data we are interested in at least lives within HTML tables inside of a web page; however, even where tables are defined, often the content of the cells has more than only the numeric or categorical values of interest to us.  For example, a given cell might contain commentary on the data point or a footnote providing a source for the information.  At other times, of course, the data we are interested in is not in HTML tables at all, but structured in some other manner across a web page.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this section, we will first use the R library **rvest** to extract some tabular data, then use **BeautifulSoup** in Python to work with some non-tabular data.  This shifting tool choice is not because one tool or the other is uniquely capable of doing the task we use it for, nor even is one necessarily better than the other at it.  I simply want to provide a glimpse into a couple different tools for performing a similar task.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the Python world, the framework **Scrapy** is also widely used—it does both more and less than BeautifulSoup. Scrapy can actually pull down web pages, and navigate dynamically amongst them while BeautifulSoup is only interested in the parsing aspect, and it assumes you have used some other tool or library (such as **Requests**) to actually obtain the HTML resource to be parsed.  For what it does, BeautifulSoup is somewhat friendlier and is remarkably well able to handle malformed HTML.  In the real world, what gets called "HTML" is often only loosely conformant to any actual format standards, and hence web browsers, for example, are quite sophisticated (and complicated) in providing reasonable rendering of only vaguely structured tag soups.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    At the time of this writing, in 2020, the Covid-19 pandemic is ongoing, and the exact contours of the disease worldwide are changing on a daily basis.  Given this active change, the current situation is too much of a moving target to make a good example (and too politically and ethically laden).  Let us look at some data from a past disease though to illustrate web scraping.  While there are surely other sources for similar data we could locate, and some are most likely  in immediately readable formats, we will collect our data from the Wikipedia article on the 2009 flu pandemic.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A crucial fact about web pages is that they can be and often are modified by their maintainers.  There are times when the Wayback Machine (https://archive.org/web/) can be used to find specific historical versions. Data that is available at a given point in time may not continue to be in the future at a given URL.  Or even where a web page maintains the same underlying information, it may change details of its format that would change the functionality of our scripts for processing the page.  On the other hand, many changes represent exactly the updates in data values that are of interest to us, and the dynamicness of a web page is exactly its greatest value.  These are tradeoffs to keep in mind when scraping data from the web.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### HTML Tables
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Wikipedia has a great many virtues, and one of them is its versioning of its pages.  While a default URL for a given topic has a friendly and straightforward spelling that can often even be guessed from the name of a topic, Wikipedia also provides a URL parameter in its query strings that identifies an exact version of the web page that should remain bitwise identical for all time.  There are a few exceptions to this permanence; for example, if an article is deleted altogether it may become inaccessible.  Likewise if a template is part of a renaming, as unfortunately occured during the writing of this book, a "permanent" link can break.  Let us examine the Wikipedia page we will attempt to scrape in this section.
    """)


@app.cell
def _():
    # Same string composed over two lines for layout
    # XXXX substituted for actual ID because of discussed breakage
    url2009 = ("https://en.wikipedia.org/w/index.php?"
               "title=2009_flu_pandemic&oldid=XXXX")

    # A version of the original table can still be found here: 
    # https://te.wikipedia.org/wiki/%E0%B0%AE%E0%B1%82%E0%B0%B8:2009_flu_pandemic_data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The particular part of that previous page that we are interested in is an infobox about halfway down the article.  It looks like this in my browser:
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="img/Flu2009-infobox.png" alt="2009 Flu Infobox" width="40%"/>

    __Image: Wikipedia Infobox in Article "2009 Flu Pandemic"__
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Constructing a script for web scraping inevitably involves a large amount of trial-and-error.  In concept, it might be possible to manually read the underlying HTML before processing it, and correctly identify the positions and types of the element of interest.  In practice, it is always quicker to eyeball the partially filtered or indexed elements, and refine the selection through repetition.  For example, in this first pass, I determined that the "cases by region" table was number 4 on the web page by enumerating through earlier numbers and visually ruling them out.  As rendered by a web browser, it is not always apparent what element is a table; it is also not necessarily the case that an elements being rendered visually above another actually occurs earlier in the underlying HTML.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This first pass also already performs a little bit of cleanup in value names.  Through experimentation, I determined that some region names contain an HTML &lt;br/&gt; which is stripped in the below code, leaving no space between words.  In order to address that, I replace the HTML break with a space, then need to reconstruct an HTML object from the string and select the table again.

    ```R
    page <- read_html(url2009)
    table <- page %>%
        html_nodes("table") %>%
        .[[4]] %>%
        str_replace_all("<br>", " ") %>%
        minimal_html() %>%
        html_node("table") %>%
        html_table(fill = TRUE)
    head(table, 3)
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This code produced the following (before the template change issue):

    ```
       2009 flu pandemic data 2009 flu pandemic data 2009 flu pandemic data
    1                    Area       Confirmed deaths                   <NA>
    2       Worldwide (total)                 14,286                   <NA>
    3 European Union and EFTA                  2,290                   <NA>
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Although the first pass still has problems, all the data is basically present, and we can clean it up without needing to query the source further.  Because of the nested tables, the same header is incorrectly deduced for each column.  The more accurate headers are relegated to the first row.  Moreover, an extraneous column that contains footnotes was created (it has content in some rows below those shown by `head()`).  Because of the commas in numbers over a thousand, integers were not inferred.  Let us convert the data.frame to a tibble
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ```R
    data <- as_tibble(table,
            .name_repair = ~ c("Region", "Deaths", "drop")) %>%
        select(-drop) %>%
        slice(2:12) %>%
        mutate(Deaths = as.integer(gsub(",", "", Deaths)),
               Region = as.factor(Region))
    data
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And this might give us a helpful table like:

    ```
    # A tibble: 11 x 2
       Region                                    Deaths
       <fct>                                      <int>
     1 Worldwide (total)                          14286
     2 European Union and EFTA                     2290
     3 Other European countries and Central Asia    457
     4 Mediterranean and Middle East               1450
     5 Africa                                       116
     6 North America                               3642
     7 Central America and Caribbean                237
     8 South America                               3190
     9 Northeast Asia and South Asia               2294
    10 Southeast Asia                               393
    11 Australia and Pacific                        217
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Obviously this is a very small example that could easily be typed in manually.  The general techniques shown might be applied to a much larger table.  More significantly, they might also be used to scrape a table on a web page that is updated frequently.  2009 is strictly historical, but other data is updated every day, or even every minute, and a few lines like the ones shown could pull down current data each time it needs to be processed.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Non-Tabular Data
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For our processing of a non-tabular source, we will use Wikipedia as well.  Again, a topic that is of wide interest and not prone to deletion is chosen.  Likewise, a specific historical version is indicated in the URL, just in case the page changes its structure by the time you read this.  In a slightly self-referential way, we will look at the article that lists HTTP status codes in a term/definition layout.  A portion of that page renders in my browser like this:
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="img/HTTP-status-codes.png" alt="HTTP status codes" width="50%"/>

    __Image: HTTP Status Codes, Wikipedia Definition List__
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Numerous other codes are listed in the articles that are not in the screenshot.  Moreover, there are section divisions and other descriptive elements or images throughout the page.  Fortunately, Wikipedia tends to be very regular and predictable in its use of markup.  The URL we will examine is:
    """)


@app.cell
def _():
    url_http = ("https://en.wikipedia.org/w/index.php?"
                "title=List_of_HTTP_status_codes&oldid=947767948")
    return (url_http,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The first thing we need to do is actually retrieve the HTML content.  The Python standard library module `urllib` is perfectly able to do this task.  However, even its [official documentation](https://docs.python.org/3/library/urllib.request.html#module-urllib.request) recommends using the third-party package Requests for most purposes.  There is nothing you *cannot* do with `urllib`, but often the API is more difficult to use, and is unnecessarily complicated for historical/legacy reasons. For simple things, like what is shown in this book, it makes little difference; for more complicated tasks, getting in the habit of using Requests is a good idea.  Let us open a page and check the status code returned.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: network: remote URL fetch (requests.get of Wikipedia page)
#     import requests
#     resp = requests.get(url_http)
#     resp.status_code
#     return (resp,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The raw HTML we retrieved is not especially easy to work with.  Even apart from the fact it is compacted to remove extra whitespace, the general structure is a "tag soup" with various things nested in various places, and in which basic string methods or regular expressions do not help us very much in identifying the parts we are interested in.  For example, here is a short segment from somewhere in the middle.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     pprint(resp.content[43400:44000], width=55)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    What we would like is to make the tag soup beautiful instead.  The steps in doing so are first creating a "soup" object from the raw HTML, then using methods of that soup to pick out the elements we care about for our data set. As with the R and rvest version—as indeed, with any library you decide to use—finding the right data in the web page will involve trial-and-error.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     from bs4 import BeautifulSoup
#     soup = BeautifulSoup(resp.content)
#     return (soup,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As a start at our examination, we noticed that the status codes themselves are each contained within an HTML &lt;dt&gt; element.  Below we display the first and last few of the elements identified by this tag.  Everything so identified is, in fact, a status code, but I only know that from manual inspection of all of them (fortunately, eyeballing fewer than 100 items is not difficult; doing so with a million would be infeasible).  However, if we look back at the original web page itself, we will notice that two AWS custom codes at the end are not captured because the page formatting is inconsistent for those.  In this section, we will ignore those, having determined they are not general purpose anyway.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     codes = soup.find_all('dt')
#     for code in codes[:5] + codes[-5:]:
#         print(code.text)
#     return (codes,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It would be nice if each &lt;dt&gt; were matched with a corresponding &lt;dd&gt;.  If it were, we could just read all the &lt;dd&gt; definitions and zip them together with the terms.   Real-world HTML is messy.  It turns out—and I discovered this while writing, not by planning the example—that there are sometimes more than one (and potentially sometimes zero) &lt;dd&gt; elements following each &lt;dt&gt;.  Our goal then will be to collect all of the &lt;dd&gt; elements that follow a &lt;dt&gt; until other tags occur.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the BeautifulSoup API, the empty space between elements is a node of plain text that contains exactly the characters (including whitespace) inside that span.  It is tempting to use the API `node.find_next_siblings()` in this task.  We *could* succeed doing this, but this method will fetch too much, including all subsequent &lt;dt&gt; elements after the current one.  Instead, we can use the property `.next_sibling` to get each one, and stop when needed.
    """)


@app.function
def find_dds_after(node):
    dds = []
    sib = node.next_sibling
    while True:     # Loop until a break
        # Last sibling within page section
        if sib is None:
            break
        # Text nodes have no element name
        elif not sib.name: 
            sib = sib.next_sibling
            continue
        # A definition node
        if sib.name == 'dd':
            dds.append(sib)
            sib = sib.next_sibling
        # Finished <dd> the definition nodes
        else:
            break
    return dds


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The custom function I wrote above is straightforward, but special to this purpose.  Perhaps it is extensible to similar definition lists one finds in other HTML documents.  BeautifulSoup provides numerous useful APIs, but they are building blocks for constructing custom extractors rather than foreseeing every possible structure in an HTML document. To understand it, let us look at a couple of the status codes.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     for code_1 in codes[23:26]:
#         print(code_1.text)
#         for dd in find_dds_after(code_1):
#             print('  ', dd.text[:40], '...')


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The HTTP 401 response contains two separate definition blocks. Let us apply the function across all the HTTP code numbers.  What is returned is a list of definition blocks; for our purpose we will join the text of each of these with a newline.  In fact, we construct a data frame with all the information of interest to us in the next cells.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     data = []
#     for code_2 in codes:
#         number = code_2.text[:3]  # All codes are 3 character numbers
#         text, note = (code_2.text[4:], '')
#         if ' (' in text:  # parenthetical is not part of status
#             text, note = text.split(' (')
#             note = note.rstrip(')')
#         description = '\n'.join((t.text for t in find_dds_after(code_2)))
#         data.append([int(number), text, note, description])  # Compose description from list of strings
#     return (data,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    From the Python list of lists, we can create a Pandas DataFrame for further work on the data set.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (network fetch)
#     (pd.DataFrame(data, 
#                   columns=["Code", "Text", "Note", "Description"])
#         .set_index('Code')
#         .sort_index()
#         .head(8))


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Clearly, the two examples this book walked through in some details are not general to all the web pages you may wish to scrape data from.  Organization into tables and into definition lists are certainly two common uses of HTML to represent data, but many other conventions might be used.  Particular domain specific—or likely page specific—`class` and `id` attributes on elements is also a common way to mark the structural role of different data elements.  Libraries like rvest, BeautifulSoup, and scrapy all make identification and extraction of HTML by element attributes straightforward as well.  Simply be prepared to try many variations on your web scraping code before you get it right.  Generally, your iteration will be a narrowing process; each stage *needs to*include the information desired, it becomes a process of removing the parts you do not want through refinement.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Command-Line Scraping
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Another approach that I have often used for web scraping is to use the command-line web browsers `lynx` and `links`. Install either or both with your system package manager. These tools can dump HTML contents as text which is, in turn, relatively easy to parse if the format is simple.  There are many times when just looking for patterns of intentation, vertical space, searching for particular keywords, or similar text processing, will get the data you need more quickly than the trial-and-error of parsing libraries like rvest or BeautifulSoup.  Of course, there is always a certain amount of eyeballing and retrying commands.  For people who are well versed in text processing tools, this approach is worth considering.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The two similar text-mode web browsers both share a `-dump` switch that outputs non-interactive text to STDOUT.  Both of them have a variety of other switches that can tweak the rendering of the text in a variety of ways.  The output from these two tools is similar, but the rest of your scripting will need to pay attention to the minor differences.  Each of these browsers will do a very good job of dumping 90% of web pages as text that is easy to process.  Of the problem 10% (a hand waving percentage, not a real measure), often one or the other tool will produce something reasonable to parse.  In certain cases, one of these browsers may produce useful results and the other will not.  Fortunately, it is easy simply to try both for a given task or site.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us look at the output from each tool against a portion of the HTTP response code page.  Obviously, I experimented to find the exact line ranges of output that would correspond.  You can see that only incidental formatting differences exist in this friendly HTML page. First with `lynx`:
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: network: remote URL fetch (lynx text-mode browser)
#     bash(r"""
# base='https://en.wikipedia.org/w/index.php?title='
# url="$base"'List_of_HTTP_status_codes&oldid=947767948'
# lynx -dump $url | sed -n '397,406p'
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    And the same part of the page again, but this time with `links`:
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: network: remote URL fetch (links text-mode browser)
#     bash(r"""
# base='https://en.wikipedia.org/w/index.php?title='
# url="$base"'List_of_HTTP_status_codes&oldid=947767948'
# links -dump $url | sed -n '377,385p'
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The only differences here are one space difference in indentation of the definition element and some difference in the formatting of footnote links in the text.  In either case, it would be easy enough to define some rules for the patterns of terms and their definitions.  Something like this:

    * Look for a line that starts with 3 spaces followed by a 3 digit number;
    * Accumulate all non-blank lines following that, stop at blank line;
    * Strip the footnote/link markers from the texts;
    * Split the code number and text in the same manner as in the previous example.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us wave goodbye to the Scylla of HTML, as we pass by, and fall into the Charybdis of PDF.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Portable Document Format
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > This functionary grasped it in a perfect agony of joy, opened it with
    > a trembling hand, cast a rapid glance at its contents, and then,
    > scrambling and struggling to the door, rushed at length unceremoniously
    > from the room and from the house.<br/>–Edgar Allan Poe
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Concepts**:

    * Identifying tabular regions
    * Extracting plain text
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are a great many commercial tools to extract data which has become hidden away in PDF (portable document format) files.  Unfortunately, many organizations—government, corporate, and others—issue reports in PDF format but do not provide data formats more easily accessible to computer analysis and abstraction.  This is common enough to have provided impetus for a cottage industry of tools for semi-automatically extracting data back out of these reports.  This book does not recommend use of proprietary tools about which there is no guarantee of maintenance and improvement over time; as well, of course, those tools cost money and are an impediment to cooperation among data scientists who work together on projects without necessarily residing in the same "licensing zone."
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are two main elements that are likely to interest us in a PDF file.  An obvious one is tables of data, and those are often embedded in PDFs.  Otherwise, a PDF can often simply be treated as a custom text format, as we discuss in a section below.  Various kinds of lists, bullets, captions, or simply paragraph text, might have data of interest to us.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are two open source tools I recommend for extraction of data from PDFs.  One of these it the command-line tool `pdftotext` which is part of the **Xpdf** and derived **Poppler** software suites.  The second is a Java tool called **tabula-java**.  Tabula-java is in turn the underlying engine for the GUI tool **Tabula**, and also has language bindings for Ruby (**tabula-extractor**), Python (**tabula-py**), R (**tabulizer**), and Node.js (**tabula-js**).  Tabula creates a small web server that allows interaction within a browser to do operations like creating lists of PDFs and selecting regions where tables are located.  The Python and R bindings also allow direct creation of data frames or arrays, with the R binding incorporating an optional graphical widget for region selection.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For this discussion, we do not use any of the language bindings, nor the GUI tools.  For one-off selection of one-page data sets, the selection tools could be useful, but for automation of recurring document updates or families of similar documents, scripting is needed.  Moreover, while the various language bindings are perfectly suitable for scripting, we can be somewhat more language agnostic in this section by limiting ourselves to the command-line tool of the base library.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As an example for this section, let us use a PDF that was output from the preface of this book itself.  There may have been small wording changes by the time you read this, and the exact formatting of the printed book or ebook will surely be somewhat different from this draft version.  However, this nicely illustrates tables rendered in several different styles that we can try to extract as data.  There are three tables, in particular, which we would like to capture.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="img/preface-1.png" alt="Preface page 5" width="50%"/>

    __Image: Page 5 of Book Preface__
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On page 5 of the draft preface, a table is rendered by both Pandas and tibble, with corresponding minor presentation differences.  On page 7 another table is included that looks somewhat different again.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="img/preface-2.png" alt="Preface page 7" width="50%"/>

    __Image: Page 7 of Book Preface__
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Running tabula-java requires a rather long command line, so I have created a small bash script to wrap it on my personal system:

    ```bash
    #!/bin/bash
    # script: tabula
    # Adjust for your personal system path
    TPATH='/home/dmertz/git/tabula-java/target'
    JAR='tabula-1.0.4-SNAPSHOT-jar-with-dependencies.jar'
    java -jar "$TPATH/$JAR" $@
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Extraction will sometimes automatically recognize tables per page with the `--guess` option, but you can get better control by specifying a portion of a page where tabula-java should look for a table.  We simply output to STDOUT in the following code cells, but outputting to a file is just another option switch.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/Preface-snapshot.pdf (and tabula-java not installed)
#     bash(r"""
# tabula -g -t -p5 data/Preface-snapshot.pdf
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tabula does a good, but not perfect, job. The Pandas style of setting the name of the index column below the other headers threw it off slightly.  There is also a spurious first column that is usually empty strings, but has a header as the output cell number.  However, these small defects are very easy to clean up, and we have a very nice CSV of the actual data in the table.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Remember from just above, however, that page 5 actually had *two tables* on it.  Tabula-java only captured the first one, which is not unreasonable, but is not all the data we might want.  Slightly more custom instructions (determined by moderate trial-and-error to determine the region of interest) can capture the second one.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/Preface-snapshot.pdf (and tabula-java not installed)
#     bash(r"""
# tabula -a'%72,13,90,100' -fTSV -p5 data/Preface-snapshot.pdf
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    To illustrate the output options, we chose tab-delimited rather than comma-separated for the output.  A JSON output is also available. Moreover, by adjusting the left margin (as percent, but as typographic points is also an option), we can eliminate the unecessary row numbers.  As before, the ingestion is good but not perfect.  The tibble formatting of data type markers is superfluous for us.  Discarding the two rows with unnecessary data is straightforward.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Finally for this example, let us capture the table on page 7 that does not have any of those data frame library extra markers.  This one is probably more typical of the tables you will encounter in real work.  For the example, we use points rather than page percentage to indicate the position of the table.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/Preface-snapshot.pdf (and tabula-java not installed)
#     bash(r"""
# tabula -p7 -a'120,0,220,500' data/Preface-snapshot.pdf
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The extraction here is perfect, although the table itself is less than ideal in that it it repeats the number/color pairs twice.  However, that is likewise easy enough to modify using data frame libraries.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The tool tabula-java, as the name suggests, is only really useful for identifying tables.  In contrast, pdftotext creates a *best-effort* purely text version of a PDF.  Most of the time this is quite good.  From that, standard text processing and extraction techniques usually work well, including those that parse tables.  However, since an entire document (or a part of it selected by pages) is output, that lets us work with other elements like bullet lists, raw prose, or other identifiable data elements of a document.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/Preface-snapshot.pdf (and pdftotext not installed)
#     bash(r"""
# Start with page 7, tool writes to .txt file 
# Use layout mode to preserve horizontal position
# pdftotext -f 7 -layout data/Preface-snapshot.pdf
# Remove 25 spaces from start of lines
# Wrap other lines that are too wide
# sed -E 's/^ {,25}//' data/Preface-snapshot.txt |
#     fmt -s | 
#     head -20
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The tabular part in the middle would be simple to read as a fixed width format.  The bullets at top or the paragraph at bottom might be useful for other data extraction purposes.  In any case, it is plain text at this point, which is easy to work with.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us turn now to analyzing images, mostly for their metadata and overall statistical characteristics.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Image Formats
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > As the Chinese say, 1001 words is worth more than a picture.<br/>–John McCarthy<sup><i>picture</i></sup>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div id="picture"
         style="display: inline-block; margin: 0 5% 0 5%; border-style: solid; border-width: 1px">
         <i>picture</i><br/>
    The quote McCarthy plays off of is not, of course, of ancient Chinese origin.  Like much early 20th century American sinophilia—inevitably tinged with sinophobia—it originated with an advertising agency.  Henrik Ibsen had said "A thousand words leave not the same deep impression as does a single deed" prior to his 1906 death.  This was adapted in March 1911, by Arthur Brisbane speaking to the Syracuse Advertising Men's Club, as "Use a picture. It's worth a thousand words." Later repetitions added the alleged source as a "Chinese proverb" or even a false attribution to Confucius specifically, presumably to lend credence to the slogan.
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Concepts**:

    * OCR and image recognition (outside scope)
    * Color models
    * Pixel statistics
    * Channel preprocessing
    * Image metadata
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For certain purposes, raster images are themselves the data sets of interest to us.  "Raster" just means rectangular collections of pixel values. The field of machine learning around image recognition and image processing is far outside the scope of this book.  The few techniques in this section might be useful to get your data ready to the point of developing input to those tools, but no further than that.  Also not considered in this book are other kinds of recognition of the *content* of images at a high-level.  For example, optical character recognition (OCR) tools might recognize an image as containing various strings and numbers as rendered fonts, and those values might be the data we care about.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If you have the misfortune of having data that is only available in printed and scanned form, you most certainly have my deep sympathy.  Scanning the images using OCR is likely to produce noisy results with many misrecognitions.  Detecting those is addressed in chapter 4 (*Anomaly Detection*); essentially you will get either wrong strings or wrong numbers when these errors happen, ideally the errors will be identifiable.  However, the specifics of those technologies are not within the current scope.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For this section, we merely want to present tools to read in images as numeric arrays, and perform a few basic processing steps that might be used in your downstream data analysis or modeling.  Within Python, the libary **Pillow** is the go-to tool (backward compatible successor to **PIL**, which is deprecated).  Within R, the **imager** library seems to be most widely used for the general purpose tasks of this section.  As a first task, let us examine and describe the raster images used in the creation of this book.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing image files (img/ directory absent)
#     from PIL import Image, ImageOps

#     for fname in glob('img/*'):
#         try:
#             with Image.open(fname) as im:
#                 print(fname, im.format, "%dx%d" % im.size, im.mode)
#         except IOError:
#             pass
#     return Image, ImageOps


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We see that mostly PNG images were used, with a smaller number of JPEGs.  Each has certain spatial dimensions, by width then height, and each is either RGB, or RGBA if it includes an alpha channel.  Other images might be HSV format.  Converting between color spaces is easy enough using tools like Pillow and imager, but it is important to be aware of which model a given image uses.  Let us read one in, this time using R.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# library(imager)
# confucius <- load.image("img/Konfuzius-1770.jpg")
# print(confucius)
# plot(confucius)
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us analyze the contours of the pixels.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Pixel Statistics
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can work on getting a feel for the data, which at heart is simply an array of values, with some tools the library provides.  In the case of imager which is built on **CImg**, the internal representation is 4-dimensional.  Each plane is  an X by Y grid of pixels (left-to-right, top-to-bottom).  However, the format can represent a stack of images—for example, an animation—in the depth dimension.  The several color channels (if the image is not grayscale) are the final dimension of the array.  The Confucius example is a single image, so the third dimension is of length one.  Let us look at some summary data about the image.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# grayscale(confucius) %>% 
#     hist(main="Luminance values in Confucius drawing")
#     """)
    return


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# Save histogram to disk
# png("img/(Ch03)Luminance values in Confucius drawing.png", width=1200)
# grayscale(confucius) %>% 
#     hist(main="Luminance values in Confucius drawing")
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Perhaps we would like to look at the distribution only of one color channel instead.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# B(confucius) %>% 
#     hist(main="Blue values in Confucius drawing")
#     """)
    return


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# Save histogram to disk
# png("img/(Ch03)Blue values in Confucius drawing.png", width=1200)
# B(confucius) %>% 
#     hist(main="Blue values in Confucius drawing")
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The histograms above simply utilize the standard R histogram function.  There is nothing special about the fact that the data represents an image.  We could perform whatever statistical tests or summarizations we wanted on the data to make sure it *makes sense* for our purpose; a histogram is only a simple example to show the concept.  We can also easily transform the data into a tidy data frame.  As of this writing, there is an "impedance error" in converting directly to a tibble, so the below cell uses an intermediate data.frame format. Tibbles are *often* but not *always* drop in replacements when functions were written to work with data.frame objects.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# data <- as.data.frame(confucius) %>%
#     as_tibble %>%
    # channels 1, 2, 3 (RGB) as factor
#     mutate(cc = as.factor(cc))
# data
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With Python and PIL/Pillow, working with image data is very similar.  As in R, the image is an array of pixel values with some metadata attached to it.  Just for fun, we use a variable name with Chinese characters to illustrate that such is supported in Python.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
    # Courtesy name: Zhòngní (仲尼)
    # "Kǒng Fūzǐ" (孔夫子) was coined by 16th century Jesuits
#     仲尼 = Image.open('img/Konfuzius-1770.jpg')
#     data_1 = np.array(仲尼)
#     print('Image shape:', data_1.shape)
#     print('Some values\n', data_1[:2, :, :])
#     return (仲尼,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In the Pillow format, images are stored as 8-bit unsigned integers rather than as floating-point numbers in [0.0, 1.0] range.  Converting between these is easy enough, of course, as is other normalization.  For example, for many neural network tasks, the prefered representation is values centered at zero with standard deviation of one.  The array used to hold Pillow images in 3-dimensional since it does not have provision for stacking multiple images in the same object.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Channel Manipulation
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It might be useful to perform manipulation of image data before processing.  The below example is contrived, and similar to one used in the library tutorial.  The idea in the next few code lines is that we will mask the image based on the values in the blue channel, but then use that to selectively zero-out red values.  The result is not visually attractive for a painting, but one can imagine it might be useful for e.g. medical imaging or false-color radio astronomy images (I am also working around making a transformation that is easily visible in a monochrome book as well as in full color).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The convention used in the `.paste()` method is a bit odd.  The rule is: Where the mask is 255, copied as is; where mask is 0, preserve current value (blend if intermediate). The effect overall in the color version is that in the mostly red-tinged image, the greens dominate at the edges where the image had been most red.  In grayscale it mostly just darkens the edges.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
    # split the Confucius image into individual bands
#     source = 仲尼.split()
#     R, G, B = (0, 1, 2)
#     mask = source[B].point(lambda i: 255 if i < 100 else 0)
    # select regions where blue is less than 100
#     source[R].paste(0, None, mask)
#     im_1 = Image.merge(仲尼.mode, source)
#     im_1.save('img/(Ch03)Konfuzius-bluefilter.jpg')
#     ImageOps.scale(im_1, 0.5)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The original in comparison.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
#     ImageOps.scale(仲尼, 0.5)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Another example we mentioned is that transformation of the color space might be useful.  For example, rather than look at colors red, green, and blue, it might be that hue, saturation, and lightness are better features for your modeling needs.  This is a deterministic transformation of the data, but emphasizing different aspects.  It is something analogous to the decompositions like principal component analysis that is discussed in chapter 7 (*Feature Engineering*).  Here we convert from an RGB to HSL representation of the image.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# confucius.hsv <- RGBtoHSL(confucius)
# data <- as.data.frame(confucius.hsv) %>%
#     as_tibble %>%
    # channels 1, 2, 3 (HSV) as factor
#     mutate(cc = as.factor(cc))
# data
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Both the individual values and the shape of the space have changed in this transformation.  The transformation is lossless, beyond minor rounding issues.  A summary by channel will illustrate this.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/Konfuzius-1770.jpg (image assets not present)
#     R(r"""
# data %>% 
#     mutate(cc = recode(
#         cc, `1`="Hue", `2`="Saturation", `3`="Value")) %>%
#     group_by(cc) %>%
#     summarize(Mean = mean(value), SD = sd(value))
#     """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us look at perhaps the most important aspect of images to data scientists.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Metadata
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Photographic images may contain metadata embedded inside them.  Specifically, the *Exchangeable Image File Format* (Exif) specifies how such metadata can be embedded in JPEG, TIFF, and WAV formats (the last is an audio format).  Digital cameras typically add this information to the images they create, often including details such as timestamp and latitude/longitude location.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Some of the data fields within an Exif mapping are textual, numeric, or tuples; others are binary data.  Moreover, the *keys* in the mapping are from ID numbers that are not meaningful to humans directly; this mapping is a published standard, but some equipment makers may introduce their own IDs as well.  The binary fields contain a variety of types of data, encoded in various ways.  For example, some cameras may attach small preview images as Exif metadata; but simpler fields are also encoded.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The below function will utilize Pillow to return two dictionaries, one for the textual data, the other for the binary data.  Tag IDs are expanded to human readable names, where available.  Pillow uses "camel case" for these names, but other tools have different variations on capitalization and punctuation within the tag names.  The casing by Pillow is what I like to call Bactrian case—as opposed to Dromedary case—both of which differ from Python's usual "snake case" (e.g. `BactrianCase` versus `dromedaryCase` versus `snake_case`).
    """)


@app.cell
def _():
    from PIL.ExifTags import TAGS

    def get_exif(img):
        txtdata, bindata = dict(), dict()
        for tag_id in (exifdata := img.getexif()):
            # Lookup tag name from tag_id if available
            tag = TAGS.get(tag_id, tag_id)
            data = exifdata.get(tag_id)
            if isinstance(data, bytes):
                bindata[tag] = data
            else:
                txtdata[tag] = data
        return txtdata, bindata

    return (get_exif,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us check whether the Confucius image has any metadata attached.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
#     get_exif(仲尼)  # Zhòngní, i.e. Confucius


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We see that this image does not have any such metadata.  Let us look instead at a photograph taken of the author next to a Lenin statue in Minsk.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file img/DQM-with-Lenin-Minsk.jpg
    # Could continue using multi-lingual variable names by
    # choosing `Ленин`, `Ульянов` or `Мінск`
#     dqm = Image.open('img/DQM-with-Lenin-Minsk.jpg')
#     ImageOps.scale(dqm, 0.1)
#     return (dqm,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This image, taken with a digital camera, indeed has Exif metadata.  These generally concern photographic settings, which are perhaps valuable to analyze in comparing images.  This example also has a timestamp, although not in this case a latitude/longitude position (the camera used did not have a GPS sensor).  Location data, where available, can obviously be valuable for many purposes.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
#     txtdata, bindata = get_exif(dqm)
#     txtdata
#     return (bindata,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    One detail we notice in the textual data is that the tag ID 34864 was not unaliased by Pillow.  I can locate external documentation indicating that the ID should indicate "Exif.Photo.SensitivityType" but Pillow is apparently unaware of that ID.  The bytes strings may contain data you wish to utilize, but the meaning given to each field is different and must be compared to reference definitions.  For example, the field `ExifVersion` is defined as ASCII bytes, but *not* as UTF-8 encoded bytes like regular text field values.  We can view that using:
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
#     bindata['ExifVersion'].decode('ascii')


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In contrast, the tag named `ComponentsConfiguration` consists of four bytes, with each byte representing a color code.  The function `get_exif()` produces separate text and binary dictionaries (`txtdata` and `bindata`). Let us decode `bindata` with a new special function.
    """)


@app.function
def components(cc):
    colors = {0: None,
              1: 'Y', 2: 'Cb', 3: 'Cr',
              4: 'R', 5: 'G', 6: 'B'}
    return [colors.get(c, 'reserved') for c in cc]


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing image files)
#     components(bindata['ComponentsConfiguration'])


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Other binary fields are encoded in other ways.  The specifications are maintained by the Japan Electronic Industries Development Association (JEIDA).  This section intends only to give you a feel for working with this kind of metadata, and is by no means a complete reference.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us turn our attention now to the specialize binary data formats we sometimes need to work with.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Binary Serialized Data Structures
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > I usually solve problems by letting them devour me.<br/>–Franz Kafka
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Concepts**:

    * Prefer existing libraries
    * Bytes and struct data types
    * Offset layout of data
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are a great many binary formats that data might live in.  Everything very popular has grown good open source libraries, but you may encounter some legacy or in-house format for which this is not true.  Good general advice is that unless there is an ongoing and/or performance sensitive need for processing an unusual format, try to leverage existing parsers.  Custom formats can be tricky, and if one is uncommon, it is as likely as not also to be underdocumented.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If an existing tool is only available in a language you do not wish to use for your main data science work, nonetheless see if that can be easily leveraged to act only as as a means to export to a more easily accessed format.  A fire-and-forget tool might be all you need, even if it is one that runs recurringly, but asynchronously with the actual data processing you need to perform.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For this section, let as assume that the optimistic situation is not realized, and we have nothing beyond some bytes on disk, and some possibly flawed documentation to work with.  Writing the custom code is much more the job of a systems engineer than a data scientist; but we data scientists need to be polymaths, and we should not be daunted by writing a little bit of systems code.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For this relatively short section, we look at a simple and straightforward binary format.  Moreover, this is a real-world data format for which we do not actually need a custom parser.  Having an actual well-tested, performant, and bullet-proof parser to compare our toy code with is a good way to make sure we do the right thing.  Specifically, we will read data stored in the [NumPy NPY format](https://docs.scipy.org/doc/numpy/reference/generated/numpy.lib.format.html#module-numpy.lib.format), which is documented as follows (abridged):
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    * The first 6 bytes are a magic string: exactly `\x93NUMPY`.
    * The next 1 byte is an unsigned byte: the major version number of the file format, e.g. `\x01`.
    * The next 1 byte is an unsigned byte: the minor version number of the file format, e.g. `\x00`.
    * The next 2 bytes form a little-endian unsigned short int: the length of the header data HEADER_LEN.
    * The next HEADER_LEN bytes are an ASCII string which contains a Python literal expression of a dictionary.
    * Following the header comes the array data.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    First, we read in some binary data using the standard reader, using Python and NumPy, to understand what type of object we are trying to reconstruct.  It turns out that the serialization was of a 3-dimensional array of 64-bit floating-point values.  A small size was chosen for this section, but of course real-world data will generally be much larger.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/binary-3d.npy
    # COMMENTED OUT in automatic port: missing data file data/binary-3d.npy
#     arr = np.load(open('data/binary-3d.npy', 'rb'))
#     print(arr, '\n', arr.shape, arr.dtype)
#     return (arr,)


#     return
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Visually examining the bytes is a good way to have a better feel for what is going on with the data.  NumPy is, of course, a clearly and correctly documented project; but for some hypothetical format, this is an opportunity to potentially identify problems with the documentation not matching the actual bytes.  More subtle issues may arise in the more detailed parsing; for example, the meaning of bytes in a particular location can be contingent on flags occurring elsewhere.  Data science is, in surprisingly large part, a matter of eyeballing data.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/binary-3d.npy
#     bash(r"""
# hexdump -Cv data/binary-3d.npy
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As a first step, let us make sure the file really does match the type we expect in having the correct "magic string."  Many kinds of files are identified by a characteristic and distinctive first few bytes.  In fact, the common utility on Unix-like systems, `file` uses exactly this knowledge via a database describing many file types.  For a hypothetical rare file type (i.e. not NumPy), this utility may not know about the format; nonetheless, the file might still have such a header.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/binary-3d.npy
#     bash(r"""
# file data/binary-3d.npy
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    With that, let us open a file handle for the file, and proceed with trying to parse it according to its specification.  For this, in Python, we will simply open the file in bytes mode, so as not to convert to text, and read various segments of the file to verify or process portions.  For this format, we will be able to process it strictly sequentially, but in other cases it might be necessary to seek to particular byte positions within the file.  The Python `struct` module will allow us to parse basic numeric types from bytestrings.  The `ast` module will let us create Python data structures from raw strings without a security risk that `eval()` can encounter.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/binary-3d.npy
#     import struct, ast
#     binfile = open('data/binary-3d.npy', 'rb')

    # Check that the magic header is correct
#     if binfile.read(6) == b'\x93NUMPY':
#         vermajor = ord(binfile.read(1))
#         verminor = ord(binfile.read(1))
#         print(f"Data appears to be NPY format, "
#               f"version {vermajor}.{verminor}")
#     else:
#         print("Data in unsupported file format")
#         print("*** ABORT PROCESSING ***")
#     return ast, binfile, struct


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Next we need to determine how long the header is, and then read it in.  The header is always ASCII in NPY version 1, but may be UTF-8 in version 3.  Since ASCII is a subset of UTF-8, decoding does no harm even if we do not check the  version.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing data file data/binary-3d.npy)
    # Little-endian short int (tuple 0 element)
#     header_len = struct.unpack('<H', binfile.read(2))[0]
    # Read specified number of bytes
    # Use safer ast.literal_eval()
#     header = binfile.read(header_len)
    # Convert header bytes to a dictionary
#     header_dict = ast.literal_eval(header.decode('utf-8'))
#     print(f"Read {header_len} bytes "
#           f"into dictionary: \n{header_dict}")
#     return (header_dict,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    While this dictionary stored in the header gives a nice description of the dtype, value order, and the shape, the convention used by NumPy for value types is different from that used in the `struct` module.  We can define a (partial) mapping to obtain the correct spelling of the data type for the reader.  We only define this mapping for some data types encoded as *little-endian*, but the *big-endian* versions would simply have a greater-than sign instead.  The key for 'fortran_order' indicates whether the fastest or slowest varying dimension is contiguous in memory.  Most systems use "C order" instead.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We are not aiming for high-efficiency here, but in minimizing code.  Therefore, I will expediently read the actual data into a simple list of values first, then later convert that to a NumPy array.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing data file data/binary-3d.npy)
    # Define spelling of data types and find the struct code
#     dtype_map = {'<i2': '<i', '<i4': '<l', '<i8': '<q',
#                  '<f2': '<e', '<f4': '<f', '<f8': '<d'}
#     dtype = header_dict['descr']
#     fcode = dtype_map[dtype]
    # Determine number of bytes from dtype spec
#     nbytes = int(dtype[2:])

    # List to hold values
#     values = []

    # Python 3.8+ "walrus operator"
#     while val_bytes := binfile.read(nbytes):
#         values.append(struct.unpack(fcode, val_bytes)[0])
    
#     print("Values:", values)
#     return dtype, values


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let us convert the raw values into an actual NumPy array of appropriate shape and dtype now.  We also will look for whether to use Fortran- or C-order in memory.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing data file data/binary-3d.npy)
#     shape = header_dict['shape']
#     order = 'F' if header_dict['fortran_order'] else 'C'
#     newarr = np.array(values, dtype=dtype, order=order)
#     newarr = newarr.reshape(shape)
#     print(newarr, '\n', newarr.shape, newarr.dtype)
#     print("\nMatched standard parser:", (arr == newarr).all())


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Just as binary data can be oddball, so can text.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Custom Text Formats

    > Need we emphasize the similarity of these two sequences? Yes, for the
    > resemblance we have in mind is not a simple collection of traits chosen
    > only in order to delete their difference. And it would not be enough to
    > retain those common traits at the expense of the others for the slightest
    > truth to result. It is rather the intersubjectivity in which the two
    > actions are motivated that we wish to bring into relief, as well as the
    > three terms through which it structures them.<br/>–Jacques Lacan
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Concepts**:

    * Line-oriented and hierarchical structures
    * Heuristics to identify data of interest
    * Character encodings and mojibake
    * Guessing with chardet (character detection)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In life as a data scientist—but especially if you occasionally wear the hat of a systems administrator or similar role, you will encounter textual data with unusual formats.  Log files are one common source of these kinds of files.  Many or most log files *do* stick to the record-per-line convention; if so, we are given an easy way to separate records.  From there, a variety of rules or heuristics can be used to determine exactly what *kind* of record the line corresponds to.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Not all log files, however, stick to a line convention.  Moreover, over time, you will likewise encounter other types of files produced by tools that store nested data and chose to create their own format rather than use some widely used standard.  For hierarchical or other non-tabular structures the motivation for eschewing strict record-per-line format is often compelling and obvious.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In many cases, the authors of the programs creating one-off formats are entirely free of blame.  Standard formats for representing non-tabular data did not exist a decade prior to this writing in 2020, or at least were not widely adopted across a range of programming languages in that not-so-distant past.  Depending on your exact domain, legacy data and formats are likely to dominate your work.  For example, JSON was first standardized in 2013, as ECMA-404.  YAML was created in 2001, but not widely used before approximately 2010.  XML dates to 1996, but has remained unwieldy for human-readable formats since then.  Hence many programmers have gone their own way, and left as traces the files you now need to import, analyze, and process.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### A Structured Log
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Scanning my own system, I found a good example of a reasonably human-readable log file that is not parsable in a line-oriented manner.  The Perl package management tool `cpan` logs the installation actions of each library it manages.  The format used for such logs varies per package (very much in a Perl style).  The package *Archive::Zip* left the discussed log on my system (for its self-tests).  This data file contains sections that are actual Perl code defining test classes, interspersed with unformatted output messages.  Each of the classes has a variety of attributes, largely overlapping but not identical.  A sensible memory data format for this is a data frame with mising values marked where a given attribute name does not exist for a class.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Obviously, we could use Perl itself to process those class definitions. However, that is unlikely to be the programming language we wish to use actually to work with the data extracted.  We will use Python to read the format, and use only heuristics about what elements we expect.  Notably, we **cannot** statically parse Perl, which task was shown to be strictly equivalent to solving the *[halting problem](https://en.wikipedia.org/wiki/Halting_problem)* by Jeffrey Kegler in several 2008 essays for [The Perl Review](http://www.jeffreykegler.com/Home/perl-and-undecidability).  Nonetheless, the output in our example uses a friendly, but not formally defined, subset of the Perl language.  Here is a bit of the file being processed.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/archive-zip.log
#     bash(r"""
# head -25 data/archive-zip.log
# """)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Computer science theory to the side, we can notice some patterns in the file that will suffice for us.  Every *record* that we care about starts a line with a dollar sign, which is the marker used for variable names in Perl and some other languages.  That line also happens to follow with the class constructor `bless()`.  We find the end of the record by a line ending with `);`.  On that same last line, we also find the name of the class being defined, but we do not, in this example, wish to retain the common prefix `Archive::Zip::` that they all use.  Also stipulated for this example is that we will not try to process any additional data that is contained in the output lines.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Clearly it would be possible to create a valid construction of a Perl class that our heuristic rules will fail to capture accurately.  But our goal here is not to implement the Perl language, but only to parse the very small subset of it contained in this particular file (and hopefully cover a family of similar logs that may exist for other CPAN libraries). A small state machine is constructed to branch within a loop over lines of the file.
    """)


@app.cell
def _(ast):
    def parse_cpan_log(fh):
        "Take a file-like object, produce a DF of classes generated"
        import pandas as pd
        # Python dictionaries are ordered in 3.6+
        classes = {}
        in_class = False
    
        for n, line in enumerate(fh):
            # Remove surrounding whitespace
            line = line.strip()
            # Is this a new definition?
            if line.startswith('$'):
                new_rec = {}
                in_class = True  # One or more variables contain the "state"
            
            # Is this the end of the definition?
            elif line.endswith(');'):
                # Possibly fragile assumption of parts of line
                _, classname, _ = line.split()
                barename = classname.replace('Archive::Zip::', '')
                # Just removing extra quotes this way
                name = ast.literal_eval(barename)
                # Distinguish entries with same name by line number
                classes[f"{name}_{n}"] = new_rec
                in_class = False
            
            # We are still finding new key/val pairs
            elif in_class:
                # Split around Perl map operator
                key, val = [s.strip() for s in line.split('=>')]
                # No trailing comma, if it was present
                val = val.rstrip(',')
                # Special null value needs to be translated
                val = "None" if val == "undef" else val
                # Also, just quote variables in vals
                val = f'"{val}"' if val.startswith("$") else val
                # Safe evaluate strings to Python objects
                key = ast.literal_eval(key)
                val = ast.literal_eval(val)
                # Add to record dictionary
                new_rec[key] = val
            
        return pd.DataFrame(classes).T

    return (parse_cpan_log,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The function defined is a bit longer than most examples in this book, but is typical of a small text processing function.  The use of the state variable `in_class` is common when various lines may belong to one domain of parsing or another.  This pattern of looking for a start state based on something about a line, accumulating contents, then looking for a stop state based on a different line property, is very common in these kinds of tasks.  Beyond the state maintenance, the rest of the lines are, in the main, merely some minor string manipulation.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let as read and parse the data file.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/archive-zip.log
#     df = parse_cpan_log(open('data/archive-zip.log'))
#     df.iloc[:, [4, 11, 26, 35]]  # Show only few columns
#     return (df,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this case, the DataFrame might better be utilized as a Series with a hierarchical index.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: depends on commented-out cell (missing data file data/archive-zip.log)
#     with show_more_rows(25):
#         print(df.unstack())


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Character Encodings
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The question of character encodings of text formats is somewhat orthogonal to the data issues the bulk of this book addresses.  However, being able to read the content of a text file is an essential step in processing the data within it, so we should look at possible problems.  The problems that occur are an issue for "legacy encodings" but should be solved as text formats standardize on Unicode.  That said, it is not uncommon that you need to deal with files that are decades old, either preceding Unicode altogether, or created before organizations and software (such as operating systems) fully standardized their text formats to Unicode.  We will look both at the problems that arise and heuristic tools to solve them.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The American Standard Code for Information Interchange(ASCII) was created in the 1960s as a standard for encoding text data.  However, at the time, in the United States, consideration was only made to encode the characters used in English text.  This included upper and lowercase characters, some basic punctuation, numerals, and a few other special or control characters (such as newline, the terminal bell, etc).  To accommodate this collection of symbols, 128 positions were sufficient, so the ASCII standard defines only values for 8-bit bytes where the *high-order bit* is a zero.  Any byte with a high-order bit set to one is not an ASCII character.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Extending the ASCII standard in a "compatible" way are the ISO-8859 character encodings.  These were developed to cover the characters in (approximately) phonemic alphabets, primarily those originating in Europe.  Many alphabetic languages are based on Roman letters, but add a variety of diacritics that are not used in English.  Other alphabets are of moderate size, but unrelated to English in letter forms, such as Cyrillic, Greek, and Hebrew.  All of the encodings that make up the ISO-8859 family preserve the low-order values of ASCII, but encode additional characters using the high-order bits of each byte.  The problem is that 128 additional values (in a byte with 256 total values) is not large enough to accommodate all of those different extra characters, so particular members of the family (e.g. ISO-8859-6 for Arabic) use the high-order bit values in incompatible ways.  This allows English text to be represented in all encodings in this family, but each sibling is mutually incompatible.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For CJK languages (Chinese-Japanese-Korean) the number of characters needed is vastly larger than 256, so any single byte encoding is not suitable to represent these languages.  Most encodings that were created for these languages use 2-bytes for each character, but some are variable length.  However, a great many incompatible encodings were created, not only for the different languages, but also within a particular language.  For example, EUC-JP, SHIFT_JIS, and ISO-2022-JP, are all encodings used to represent Japanese text, in mutually incompatible ways.  Abugida writing systems, such as Devanagari, Telugu, or Geʽez represent syllables, and hence have larger character sets than alphabetic systems; however, most do not utilize letter case, hence roughly halving the code points needed.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Adding to the historical confusion, not only do other encodings outside of the ISO-8859 family exist for alphabetic languages (including some also covered by an ISO-8859 member), but Microsoft in the 1980s fervently pursued its "embrace-extend-extinguish" strategy to try to kill open standards.  In particular, the windows-12NN character encodings are deliberately "almost-but-not-quite" the same as corresponding ISO-8859 encodings.  For example windows-1252 uses most of the same code points as ISO-8859-1, but is just enough different not to be entirely compatible.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The sometimes amusing, but usually frustrating, result of trying to decode a byte sequence using the wrong encoding is called mojibake (meaning "character transformation" in Japanese, or more holistically "corrupted text").  Depending on the pairs of encoding used for writing and reading, the text may superficially resemble genuine text, or it might have displayed markers for unavailable characters and/or punctuation symbols that are clearly misplaced.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Unicode is a specification of code points for all characters in all human languages.  It may be *encoded* as bytes in multiple ways. However, if a format other than the default and prevalent UTF-8 is used, the file will always have a "magic number" at its start, and the first few bytes will unambiguously encode the byte-length and endianness of the encoding.  UTF-8 files are neither required nor encouraged to use a byte-order mark (BOM), but one exists that is not ambiguous with any code points.  UTF-8 itself is a variable length encoding; all ASCII characters remain encoded as a single byte, but for other characters, special values that use the high-order bit trigger an expectation to read additional bytes to decide what Unicode character is encoded. For the data scientist, it is enough to know that all modern programming languages and tools handle Unicode files seamlessly.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The next few short texts are snippets of Wikipedia articles on character encoding written for various languages.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     for fname_1 in glob('data/character-encoding-*.txt'):
#         bname = os.path.basename(fname_1)
#         try:
#             open(fname_1).read()
#             print("Read 'successfully':", bname, '\n')
#         except Exception as err:
#             print('Error in', bname)
#             print(err, '\n')


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Something goes wrong with trying to read the text in these files.  If we are so fortunate as to know the encoding used, it is easy to remedy the issue.  However, the files themselves do not record their encoding.  As well, depending on what fonts you are using for display, some characters may show as boxes or question marks on your screen, which makes identification of the problems harder.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     zh_file = 'data/character-encoding-zh.txt'
#     print(open(zh_file, encoding='GB18030').read())
#     return (zh_file,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Even if we take a hint from the filename that the encoding represents Chinese text, we will either fail or get mojibake as a result if we use the wrong encoding in our attempt.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     try:
        # Wrong Chinese encoding
#         open(zh_file, encoding='GB2312').read()
#     except Exception as err:
#         print("Error in", os.path.basename(zh_file))
#         print(err)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Note that we did not see the error immediately.  If we had only read 11 bytes, it would have been "valid" (but the wrong characters).  Likewise, the file `character-encoding-nb.txt` above would have succeeded for an entire 170 bytes without having a problem.  We can see a wrong guess going wrong in these files.  For example:
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     ru_file = 'data/character-encoding-ru.txt'
#     print(open(ru_file, encoding='iso-8859-10').read())
#     return (ru_file,)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Here we read *something*, but even without necessarily knowing any of the languages at issue, it is fairly clearly gibberish.  As readers of English, we can at least recognize the base letters that these mostly diacritic forms derive from.  They are jumbled together in a manner that doesn't follow any real sensible phonetic rules, such as vowels and consonants roughly alternating, or a meaningful capitalization pattern.  Included here is the brief English phrase "character set."
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this particular case, the text genuinely is in the ISO-8859 family, but we chose the wrong sibling among them.  This gives us one type of mojibake.  As the filename hints at, this happens to be in Russian, and uses the Cyrillic member of the ISO-8859 family.  Readers may not know the Cyrillic letters, but if you have seen any signage or text incidentally, this text will not look *obviously wrong.*
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     print(open(ru_file, encoding='iso-8859-5').read())


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Similarly, if you have seen writing in Greek, this version will perhaps not look obviously wrong.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     el_file = 'data/character-encoding-el.txt'
#     print(open(el_file, encoding='iso-8859-7').read())


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Merely being not obviously wrong in a language you are not familiar with is a weak standard to meet.  Having native, or at least modestly proficient, readers of the languages at question will help, if that is possible.  If this is not possible—which often it will not be if you are processing many files with many encodings—automated tools can make reasonable heuristic guesses.  This does not guarantee correctness, but it is suggestive.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The way the Python **chardet** module works is similar to the code in all modern web browsers.  HTML pages can declare their encoding in their headers, but this declaration is often wrong, for various reasons.  Browsers do some hand holding and try to make better guesses when the data clearly does not match declared encoding.  The general idea in this detection is threefold.  A detector will scan through multiple candidate encodings to reach a best guess.

    * Under the candidate encoding, are any of the byte values or sequences simply invalid?
    * Under the candidate encoding, is the character frequency similar to that typically encountered in the language(s) often encoded using that encoding?
    * Under the candidate encoding, are digraph frequencies similar to those typically encountered?

    We do not need to worry about the exact details of the probability ranking, just the API to use.  Implementations of the same algorithm are available in a variety of programming languages. Let us look at the guesses `chardet` makes for some of our text files.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     import chardet
#     for fname_2 in glob('data/character-encoding-*.txt'):
#         bname_1 = os.path.basename(fname_2)
#         raw = open(fname_2, 'rb').read()  # Read the file in binary mode
#         print(f'{bname_1} (best guess):')
#         guess = chardet.detect(raw)
#         print(f"    encoding: {guess['encoding']}")
#         print(f"  confidence: {guess['confidence']}")
#         print(f"    language: {guess['language']}")
#         print()


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    These guesses are only partially correct.  The language code `nb` is actually Norwegian Bokmål, not Turkish.  This guess has a notably lower probability than others.  Moreover, it was actually encoded using ISO-8859-10.  However, in this particular text, all characters are identical between ISO-8859-9 and ISO-8859-10, so that aspect is not really wrong.  A larger text would more reliably guess between Bokmål and Turkish by letter and digram frequency; it does not make much difference if that is correct for most purposes, since our concern as data scientists is to get the *data* correct.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data files data/character-encoding-*.txt
#     print(open('data/character-encoding-nb.txt', 
#                encoding='iso-8859-9').read())


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The guess about the `zh` text is wrong as well.  We have already tried reading that file as GB2312 and reached an explicit failure in doing so. This is where domain knowledge becomes relevant.  GB18030 is strictly a superset of GB2312.  In principle, the Python chardet module is aware of GB18030, so the problem is not a missing feature per se.  Nonetheless, in this case, unfortunately, chardet guesses an impossible encoding, in which one or more encoded characters do not exist in the subset encoding.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The errors in encoding inference are illustrative, even if not too serious in these particular cases.  Adding more text than 2-3 sentences would make guesses more reliable, and most text documents will be much longer.  However, text formats for non-text data will typically only have short snippets of text, often just single words in a categorical feature. The specific strings 'blue', 'mavi', 'blå', 'blau', and 'sininen' are all plausibe words in English, Turkish, Norwegian, German, and Finnish.  The a-ring character does not occur in Turkish or English, but other than that, the distinction is stictly in vocabulary not letter or digraph plausibility.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    For example, a CSV file with personal names will only have clusters of 5-10 letters for each name, not full paragraphs.  The number of letters and digraphs is small, and even if uncommon ones occur in isolation, that is hardly definitive.  If you have some domain knowlege or guidance on the problem, you could write more custom code to validate candidate encodings against language-specific wordlists (including common names); even there, you would have to allow a certain rate of non-matches for misspellings and rare words.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercises
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We present here two exercises.  One of them deals with a custom binary format, the other with web scraping.  Not every topic of this chapter is addressed in the exercises, but these two are important domains for practical data science.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Enhancing the NPY Parser
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The binary data we read from the NPY was in the simplest format we could choose.  For this exercise you want to process a somewhat more complex binary file using your own code.  Write a custom function that reads a file into a NumPy array, and test it against several arrays you have serialized using `numpy.save()` or `numpy.savez()`.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Test cases for your function are at the URLs:

    > https://www.gnosis.cx/cleaning/students.npy

    > https://www.gnosis.cx/cleaning/students.npz
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We have not previously looked at the NPZ format, but it is a zip archive of one or more NPY files, allowing both compression and storage of multiple arrays.  Ideally your function will handle both formats, and will determine which type of file you are reading based on the magic string in the first few bytes.  As a first pass, only try to parse the NPY version, then enhance from there.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Using the official readers, we can see that this array adds something the earlier example had not.  Specifically, it stores a `recarray` that combines several data types into each value in the array.  The rules we described earlier in this chapter will actually still suffice, but you have to think about them carefully.  The data we want to match in your reader will be exactly the same as using the official reader.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/students.npy
#     students = np.load(open('data/students.npy', 'rb'))
#     print(students)
#     print("\nDtype:", students.dtype)


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    When you move on to processing the NPZ format, you can compare again with the official reader.  As mentioned, this might have several arrays inside it, although only one is stored in the example.
    """)


@app.cell
def _():
    # COMMENTED OUT in automatic port: missing data file data/students.npz
#     arrs = np.load(open('data/students.npz', 'rb'))
#     print(arrs)
#     arrs.files


    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The contents of `arr_0` within the NPZ file is identical to the single array in the NPY.  However, after you have successfully parsed this NPZ file, try creating one or more others that actually do store multiple arrays, and parse those using custom code.  Decide on the best API to use for a function that may need to return either one or several arrays.  For this part of the task, the Python standard library module `zipfile` will be very helpful for you.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There is no reason this exercise has to be performed in Python.  Other programming languages are perfectly well able to read binary data, and the general steps involved will be very similar to those performed in this chapter in the Binary Serialized Data Structures section.  You could, for example, read the data within an NPY file into an R array instead.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Scraping Web Traffic

    The author's web domain, gnosis.cx, has been operating for more than two decades, and retains most of the "Web 0.5" technology and visual style it was first authored with.  One thing the web host provides, as do most others, is reports on traffic at the site (using nearly as ancient styling as that of the domain itself).  You can find the most current reports at:

    > https://www.gnosis.cx/stats/

    A snapshot of the reports current at the time of this writing are also copied to:

    > https://www.gnosis.cx/cleaning/stats/
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    An image of the report page at the time of writing is below.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="img/gnosis-traffic.png" alt="Traffic report for gnosis.cx" width="50%"/>

    __Image: Traffic Report for gnosis.cx__
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The weekly table shown is quite long since it goes back to February 2010.  The actual site is a decade older than that, but servers and logging databases were modified, losing older data.  There is also a rather large glitch of almost five years in the middle where traffic shows as zero.  The rather dramatic fall in traffic over the six weeks up to the snapshot reflects a change to using a CDN proxy for DNS and SSL (hence hiding traffic from the actual web host).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Your goal in this exercise is to write a tool to dynamically scrape the data made available in the various tables listing traffic sliced by different time increments and recurring periods (which day of week, which month of year, etc).  As part of this exercise, have your scripts generate less terrible graphs than the one shown in the screen picture (meaningless false perspective in a line graph offends good sensibility, and the apparent negative spike to negative traffic around the start of 2013 is merely inexplicable).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    It is a common need to scrape a website similar to these reports.  The pattern of having a regular and infrequently changed structure but updated contents on a daily basis, often reflects a data acquisition requirement.  A script like you will write in this exercise could run on a cronjob or under a similar mechanism, to maintain local copies and revisions of such rolling reports.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Denouement
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > They invaded the hexagons, showed credentials which were not always false,
    > leafed through a volume with displeasure and condemned whole shelves: their
    > hygienic, ascetic furor caused the senseless perdition of millions of books.<br/>
    > –Jorge Luis Borges (The Library of Babel)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Topics**: Web Scraping; Portable Document Format; Image Formats; Binary Formats; Custom Text Formats
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This chapter contemplated data sources that you may not, in your first thought, think of as *data* per se.  Within web pages and PDF document, the intention is usually to present human readable content that only contains analyzable data as a secondary concern.  In the ideal situation, whoever produced those less structured documents will also provide structured versions of the same data; however, that ideal situation is only occasionally realized.  A few nicely written Free Software libaries let us do a reasonable job of extracting meaningful data from these source, albeit always in a way that is somewhat specific to the particular document, or at least to the family or revisions, of a particular document.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Images are a very common interest in machine learning.  Drawing various conclusions about or characterizations of the content portrayed in images is a key application of deep neural networks, for example.  While those actual machine learning techniques are outside the scope of this particular book, this chapter introduced you to the basic APIs for acquiring an array/tensor representation of images, and performing some basic correction or normalization that will aid in those later machine learning models.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are formats, as well, that while directly intended as means of recording and communicating data as such, are not widely used and tooling to read them directly may not be available to you.  The specific examples we present, for both binary and textual custom formats, are ones that library support exists for (less so for the text formats this chapter examines), but the general kinds of reasoning and approach to creating custom ingestion tools presented resemble those you will need to use when you encounter an antiquated, in-house, or merely idiosyncratic, format.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The next chapter begins the next saga of this book.  These early chapters paid special attention to data formats you need to work with.  The next two chapters look at problems characteristic of data elements per se, not only their representation.  We begin by looking for anomalies in data.
    """)


if __name__ == "__main__":
    app.run()
