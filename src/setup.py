"""General utilities to facilitate pretty code in notebook cells
"""
import os
import subprocess
import sys
import tempfile

import polars as pl

def bash(cmd):
  _result = subprocess.run(
    cmd,
    shell=True,
    capture_output=True,
    text=True,
  )
  print(_result.stdout.rstrip())

def R(code, out=(), **data):
  """Approximate the Jupyter `%%R` magic by running R code via `Rscript`.

  Python → R: each keyword argument is exported into the R session as a data
  frame of the same name.  Data is written as CSV (via polars `write_csv` for
  polars DataFrames or pandas `to_csv` for pandas DataFrames, with a named
  index preserved and an unnamed default index dropped).  The R code itself
  is passed through verbatim.

  R → Python: pass one variable name, or a sequence of names, as `out`
  (analogous to `%%R -o`).  After the R code runs, those R objects are
  written as CSV and returned as a dict of polars DataFrames keyed by name;
  `None` is returned when `out` is empty.  For example:

      result = R("result <- tibble(x = 1:3)", out="result")["result"]

  Top-level expressions in `code` are auto-printed as the R console would,
  so the final expression's value is displayed, as `%%R` did.
  """
  if isinstance(out, str):
    out = (out,)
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
      # Auto-print every top-level visible expression, like the R console
      # (assignments and invisible results are not printed).
      fh.write(
        'for (e in exprs) {\n'
        '  vis <- withVisible(eval(e, envir = globalenv()))\n'
        '  if (vis$visible) print(vis$value)\n'
        '}\n'
      )
      for name in out:
        fh.write(
          f'write.csv(get("{name}"), "{os.path.join(tmp, name)}.csv", '
          'row.names = FALSE, na = "")\n'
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
    if not out:
      return None
    return {name: pl.read_csv(os.path.join(tmp, f"{name}.csv")) for name in out}
