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
    # Acknowledgements
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I give great thanks to those people who have helped make this book better.

    First and foremost, I am thankful for the careful attention and insightful suggestions of my technical editor Lucy Wan, and technical reviewer Miki Tebeka. Other colleagues and friends who have read and provided helpful comments on parts of this book, while it was in progress, include Micah Dubinko, Vladimir Shulyak, Laura Richter, Alessandra Smith, Mary Ann Sushinsky, Tim Churches, and Paris Finley.

    The text in front of you is better for their kindnesses and intelligence; all error and deficits remain mine entirely.

    I also thank the thousands of contributors who have created the Free Software I used in the creation of this book, and in so much other work I do.  No proprietary software was used by the author at any point in the production of this book.  The operating system, text editors, plot creation tools, fonts, programming languages, shells, command-line tools, and all other software used belongs to our human community rather than to any exclusive private entity.
    """)


if __name__ == "__main__":
    app.run()
