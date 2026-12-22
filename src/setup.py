"""General utilities to facilitate pretty code in notebook cells"""

import os
import subprocess
import sys
import tempfile
from textwrap import fill

from cycler import cycler
import matplotlib.pyplot as plt
import polars as pl


def bash(cmd):
    _result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
    )
    print(_result.stdout.rstrip(), end="")


def R(code, out=None, **data):
    """Approximate the Jupyter `%%R` magic by running R code via `Rscript`.

    Python → R: each keyword argument is exported into the R session as a data
    frame of the same name.  Data is written as CSV (via polars `write_csv` for
    polars DataFrames or pandas `to_csv` for pandas DataFrames, with a named
    index preserved and an unnamed default index dropped).  The R code itself
    is passed through verbatim.

    The R code should produce a data frame named `result`.  This data frame is
    returned as a polars DataFrame.  If `out` is specified, the corresponding
    variable from R is returned instead.  If no result data frame exists,
    `None` is returned.

    Top-level expressions in `code` are auto-printed as the R console would.

    Example:
        result = R("result <- tibble(x = 1:3)")

    Returns:
        A polars DataFrame containing the result data frame from R, or `None`.
    """
    with tempfile.TemporaryDirectory() as tmp:
        prelude = []
        for name, obj in data.items():
            path = os.path.join(tmp, f"{name}.csv")
            if hasattr(obj, "write_csv"):  # polars
                obj.write_csv(path)
            elif hasattr(obj, "to_csv"):  # pandas
                obj.to_csv(path, index=obj.index.name is not None)
            else:
                raise TypeError(f"Cannot export {name!r} to R: not a data frame")
            prelude.append(f'{name} <- read.csv("{path}")')

        user = os.path.join(tmp, "user.R")
        with open(user, "w") as fh:
            fh.write(code.strip("\n") + "\n")
        driver = os.path.join(tmp, "driver.R")
        with open(driver, "w") as fh:
            for line in prelude:
                fh.write(line + "\n")
            fh.write(f'exprs <- parse("{user}")\n')
            # Auto-print every top-level visible expression
            fh.write(
                "for (e in exprs) {\n"
                "  vis <- withVisible(eval(e, envir = globalenv()))\n"
                "  if (vis$visible) print(vis$value)\n"
                "}\n"
            )
            # Save the result data frame as CSV
            out_name = out if out is not None else "result"
            fh.write(
                f'if (exists("{out_name}")) {{\n'
                f'  write.csv(get("{out_name}"), "' + os.path.join(tmp, "result.csv") + '", row.names = FALSE, na = "")\n'
                '} else {{\n'
                '  # No result data frame found, create empty file to signal None\n'
                '  write.csv(data.frame(), "' + os.path.join(tmp, "result.csv") + '", row.names = FALSE, na = "")\n'
                '}}\n'
            )
        _result = subprocess.run(
            ["Rscript", "--vanilla", driver],
            capture_output=True,
            text=True,
        )
        print(_result.stdout, end="")
        if _result.returncode != 0:
            print(_result.stderr, end="", file=sys.stderr)
            raise RuntimeError(f"R code failed with exit code {_result.returncode}")

        # Check if result is empty (no data frame was created)
        result_path = os.path.join(tmp, "result.csv")
        result_df = pl.read_csv(result_path)
        if result_df.is_empty():
            return None
        return result_df


# A bit of setup for monochrome book; not needed for most work
monochrome = cycler("color", ["k", "0.5"]) * cycler("linestyle", ["-", "-.", ":"])
plt.rcParams["axes.prop_cycle"] = monochrome
plt.rcParams["figure.dpi"] = 100
plt.rcParams["savefig.dpi"] = 600


def print_err(err):
    print(err.__class__.__name__)
    print(fill(str(err)))
