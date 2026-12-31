#!/usr/bin/env python3
"""Clean a messy "in the wild" spreadsheet for data science use.

Implements the workflow analyzed for data/Excel-Pitfalls.xlsx:

  1. inspect    — read the raw cell grid (values *and* stored Python
                  types) with openpyxl, before any "smart" reader
                  guesses at structure or types;
  2. segment    — find the implicit tables: blocks of consecutive
                  non-empty rows whose first all-string row is a
                  header; whitespace-only rows are separators, not
                  data (and are reported as anomalies);
  3. extract    — build one object-dtype DataFrame per table, using
                  the original sheet row numbers as the index so
                  anomalies can cite exact cell coordinates;
  4. repair     — per column: parse timestamps with pd.to_datetime,
                  convert numeric-looking strings with pd.to_numeric,
                  strip stray whitespace from text; every conversion
                  or judgment is logged as an anomaly record;
  5. reconcile  — if the tables share key columns and have disjoint
                  value columns, outer-merge them; rows with no
                  counterpart in another table are reported;
  6. persist    — write the cleaned tables, the merged table, and the
                  anomaly report as CSV.  The source workbook is
                  never modified; this script (under version control)
                  is the record of every decision.

Usage:
    python src/clean_excel_pitfalls.py [--input data/Excel-Pitfalls.xlsx]
                                       [--outdir data] [--verbose]

Exit status is 0 even when anomalies are found; the anomaly report
is the deliverable that flags them for domain review.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.utils import get_column_letter


# --------------------------------------------------------------------------
# Phase 1: inspect
# --------------------------------------------------------------------------

def load_grid(path: Path, verbose: bool) -> tuple[str, list]:
    """Read the raw grid of the first sheet.

    Returns (sheet_title, rows) where each row is
    (row_number, [(column_index, value), ...]) for cells that are not
    None.  Whitespace-only values are *kept* here: they are content
    the spreadsheet stores, even though they carry no information.
    """
    workbook = openpyxl.load_workbook(path, data_only=True)
    if len(workbook.sheetnames) > 1:
        print(f"note: workbook has sheets {workbook.sheetnames}; "
              f"cleaning the first one only")
    sheet = workbook[workbook.sheetnames[0]]
    rows = []
    for row in sheet.iter_rows():
        cells = [(cell.column, cell.value)
                 for cell in row if cell.value is not None]
        if cells:
            rows.append((row[0].row, cells))
    if verbose:
        for row_number, cells in rows:
            print(" | ".join(
                f"{get_column_letter(ci)}{row_number}={v!r}"
                f"({type(v).__name__})" for ci, v in cells))
    return sheet.title, rows


# --------------------------------------------------------------------------
# Phase 2: segment
# --------------------------------------------------------------------------

def _is_blank(values: list) -> bool:
    """True if every value is a string of only whitespace."""
    return all(isinstance(v, str) and not v.strip() for v in values)


def _is_header(values: list) -> bool:
    """Heuristic: a header row is one where every cell is a string."""
    return all(isinstance(v, str) for v in values)


def segment(rows: list) -> tuple[list, list]:
    """Split the grid into (tables, separator_rows).

    Each table is [header_row_number, header_cells, data_rows]; each
    separator row is (row_number, cells).  A block of consecutive
    non-blank rows is treated as one table whose header is its first
    all-string row; blocks with no header row are reported as
    separators (orphan content) rather than guessed at.
    """
    blocks: list[list] = []
    separators: list = []
    block: list = []
    for row_number, cells in rows:
        values = [v for _, v in cells]
        if _is_blank(values):
            if block:
                blocks.append(block)
                block = []
            separators.append((row_number, cells))
            continue
        block.append((row_number, cells))
    if block:
        blocks.append(block)

    tables = []
    for block in blocks:
        header = next(((rn, cells) for rn, cells in block
                       if _is_header([v for _, v in cells])), None)
        if header is None:
            print(f"note: rows {[rn for rn, _ in block]} have no "
                  f"header row; treating as orphan content")
            separators.extend(block)
            continue
        header_rn, header_cells = header
        data = [(rn, cells) for rn, cells in block if rn != header_rn]
        tables.append([header_rn, header_cells, data])
    return tables, separators


# --------------------------------------------------------------------------
# Phase 3: extract
# --------------------------------------------------------------------------

def extract(table: list) -> tuple[pd.DataFrame, dict]:
    """Build an object-dtype DataFrame for one segmented table.

    The index holds the original sheet row numbers; the second return
    value maps (row_number, column) -> cell coordinate (e.g. "B3") so
    anomaly records can cite exact cells.
    """
    header_rn, header_cells, data_rows = table
    header_by_col = {ci: value for ci, value in header_cells}
    columns = list(header_by_col.values())

    records: dict = {}
    coords: dict = {}
    for row_number, cells in data_rows:
        record = {name: None for name in columns}
        row_coords: dict = {}
        for col_index, value in cells:
            name = header_by_col.get(col_index)
            if name is None:
                continue  # cell beyond the header's column range
            record[name] = value
            row_coords[name] = f"{get_column_letter(col_index)}{row_number}"
        records[row_number] = record
        coords[row_number] = row_coords

    frame = pd.DataFrame.from_dict(records, orient="index",
                                   columns=columns)
    frame.index.name = "sheet_row"
    return frame, coords


# --------------------------------------------------------------------------
# Phase 4: repair
# --------------------------------------------------------------------------

def _is_number(value) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, str):
        try:
            float(value)
            return True
        except ValueError:
            return False
    return False


def _classify(column: str, values: list) -> str:
    """Decide a column's intended type from its name and content."""
    name = column.lower()
    if any(word in name for word in ("timestamp", "date", "time")):
        return "timestamp"
    if all(_is_number(v) for v in values):
        return "numeric"
    return "text"


def repair(frame: pd.DataFrame, coords: dict, table_name: str,
           anomalies: list) -> pd.DataFrame:
    """Repair column types in place (on a copy), logging decisions."""
    fixed = frame.copy()
    for column in fixed.columns:
        present = [v for v in fixed[column] if v is not None]
        if not present:
            continue
        kind = _classify(column, present)

        def coord(row_number: str) -> str:
            return coords.get(row_number, {}).get(column, "?")

        if kind == "timestamp":
            types_seen = {type(v).__name__ for v in present}
            if len(types_seen) > 1:
                anomalies.append(dict(
                    table=table_name, column=column, issue="mixed_types",
                    detail=f"column stores {sorted(types_seen)} values",
                    action="parsed uniformly with pd.to_datetime"))
            parsed = pd.to_datetime(fixed[column], errors="coerce")
            for row_number in fixed.index[fixed[column].notna()
                                         & parsed.isna()]:
                anomalies.append(dict(
                    table=table_name, column=column,
                    coordinate=coord(row_number), sheet_row=row_number,
                    issue="unparseable_timestamp",
                    detail=repr(fixed[column].loc[row_number]),
                    action="set to NaT; flagged for review"))
            fixed[column] = parsed
        elif kind == "numeric":
            coerced = pd.to_numeric(fixed[column], errors="coerce")
            for row_number, value in zip(fixed.index, fixed[column]):
                if isinstance(value, str):
                    anomalies.append(dict(
                        table=table_name, column=column,
                        coordinate=coord(row_number),
                        sheet_row=row_number,
                        issue="numeric_stored_as_string",
                        detail=repr(value),
                        action="converted with pd.to_numeric"))
            if column.lower() == "id":
                for row_number, value in zip(fixed.index, coerced):
                    if pd.notna(value) and float(value) != int(value):
                        anomalies.append(dict(
                            table=table_name, column=column,
                            coordinate=coord(row_number),
                            sheet_row=row_number,
                            issue="non_integer_id",
                            detail=repr(value),
                            action=("quarantined for domain review; "
                                    "not silently truncated")))
            fixed[column] = coerced
        else:  # text
            fixed[column] = fixed[column].map(
                lambda v: v.strip() if isinstance(v, str) else v)
    return fixed


# --------------------------------------------------------------------------
# Phase 5: reconcile
# --------------------------------------------------------------------------

def reconcile(tables: dict, anomalies: list) -> pd.DataFrame | None:
    """Outer-merge the repaired tables on their shared key columns.

    Key columns are those present in every table; value columns are
    assumed to be the rest.  Rows whose keys find no counterpart in
    another table are reported as anomalies.
    """
    names = list(tables)
    if len(names) < 2:
        return None
    keys = sorted(set(tables[names[0]].columns))
    for name in names[1:]:
        keys = [k for k in keys if k in tables[name].columns]
    if not keys:
        print("note: tables share no key columns; skipping reconciliation")
        return None

    key_sets = {name: {tuple(row[k] for k in keys)
                       for _, row in table.iterrows()}
                for name, table in tables.items()}
    for name, table in tables.items():
        others = [n for n in names if n != name]
        for row_number, row in table.iterrows():
            key_tuple = tuple(row[k] for k in keys)
            if not any(key_tuple in key_sets[o] for o in others):
                anomalies.append(dict(
                    table=name, column=", ".join(keys),
                    sheet_row=row_number, issue="no_counterpart",
                    detail=f"keys {key_tuple} match no row in {others}",
                    action="kept in merged table with missing values"))

    merged = tables[names[0]]
    for name in names[1:]:
        merged = merged.merge(tables[name], on=keys, how="outer",
                              suffixes=("", f"__dup_{name}"))
    return merged


# --------------------------------------------------------------------------
# Phase 6: persist
# --------------------------------------------------------------------------

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input", type=Path,
                        default=Path("data/Excel-Pitfalls.xlsx"))
    parser.add_argument("--outdir", type=Path, default=Path("data"))
    parser.add_argument("--verbose", action="store_true",
                        help="dump the raw cell grid before cleaning")
    args = parser.parse_args()

    print(f"source: {args.input}  sha256:{sha256(args.input)[:16]}...")
    sheet_title, rows = load_grid(args.input, args.verbose)
    print(f"sheet: {sheet_title!r}  grid rows with content: {len(rows)}")

    segmented, separators = segment(rows)
    anomalies = []
    for row_number, cells in separators:
        for col_index, value in cells:
            anomalies.append(dict(
                table="(sheet)",
                coordinate=f"{get_column_letter(col_index)}{row_number}",
                sheet_row=row_number, issue="whitespace_only_row",
                detail=repr(value),
                action="treated as a table separator, not data"))

    tables: dict[str, pd.DataFrame] = {}
    for i, table in enumerate(segmented, start=1):
        name = f"table{i}"
        frame, coords = extract(table)
        tables[name] = repair(frame, coords, name, anomalies)
        print(f"{name}: {len(frame)} data rows, "
              f"columns {list(frame.columns)}")

    merged = reconcile(tables, anomalies)

    args.outdir.mkdir(parents=True, exist_ok=True)
    stem = args.input.stem
    outputs = []
    for name, frame in tables.items():
        path = args.outdir / f"{stem}-clean-{name}.csv"
        frame.to_csv(path)
        outputs.append(path)
    if merged is not None:
        path = args.outdir / f"{stem}-merged.csv"
        merged.to_csv(path, index=False)
        outputs.append(path)
    report_path = args.outdir / f"{stem}-anomalies.csv"
    pd.DataFrame(anomalies).to_csv(report_path, index=False)
    outputs.append(report_path)

    print(f"\nanomalies flagged: {len(anomalies)}")
    for record in anomalies:
        where = record.get("coordinate")
        if where is None and record.get("sheet_row") is not None:
            where = f"row {record['sheet_row']}"
        print(f"  {record['table']} {where or '(table)'} "
              f"[{record['issue']}]: "
              f"{record['detail']} -> {record['action']}")
    print("\nwrote:")
    for path in outputs:
        print(f"  {path}")


if __name__ == "__main__":
    main()