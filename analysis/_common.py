"""Shared helpers for the BUS 310 starter scripts.

Every starter script does the same three things:
  1. load a dataset from data/<dataset-folder>/ and print a load-and-check (shape, types, first rows),
  2. run analysis code (you and your AI agent write this part, step by step),
  3. write the numbers it computed to docs/<page>/results.json, which your GitHub Pages site reads.

Rule: every number on your site must come from running code like this. Never type a number into
results.json or the HTML by hand.
"""
from __future__ import annotations

import datetime as _dt
import json
import pathlib

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"


def data_path(folder: str, filename: str) -> pathlib.Path:
    """Path to a file in data/<folder>/. Stops with a clear message if the file is missing."""
    path = DATA / folder / filename
    if not path.exists():
        raise SystemExit(f"Missing {path.relative_to(ROOT)}. Read data/{folder}/README.md to get it.")
    return path


def load_and_check(df: pd.DataFrame, name: str, show_rows: int = 5) -> pd.DataFrame:
    """Print the shape, column types and first rows so you can check them against the data README."""
    print(f"\n=== {name}: {df.shape[0]:,} rows x {df.shape[1]} columns")
    print(df.dtypes.to_string())
    with pd.option_context("display.width", 160, "display.max_columns", 40):
        print(df.head(show_rows).to_string())
    return df


def deep_clean(obj):
    """Recursively turn numpy/pandas values (and NaN) into plain JSON values."""
    if isinstance(obj, dict):
        return {str(k): deep_clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [deep_clean(v) for v in obj]
    return _clean(obj)


def _clean(value):
    """Turn numpy/pandas values into plain JSON values (NaN becomes null)."""
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return None if not np.isfinite(value) else float(value)
    if isinstance(value, np.ndarray):
        return [_clean(v) for v in value.tolist()]
    if isinstance(value, (pd.Timestamp, _dt.date, _dt.datetime)):
        return value.isoformat()
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


class Page:
    """Collects results for one page of your site and writes docs/<page>/results.json.

    Example:
        page = Page("briefs/brief-01", "Brief 1: Joining Orders, Payments and Customers", __file__)
        page.metric("Orders (rows)", len(orders))
        page.table("Rows per file", ["File", "Rows"], [["orders", len(orders)], ["payments", len(payments)]])
        page.bar_chart("Rows per file", ["orders", "payments"], [len(orders), len(payments)], y_label="Rows")
        page.write()
    """

    def __init__(self, page: str, title: str, script: str):
        self.path = DOCS / page / "results.json"
        self.data = {
            "page": page,
            "title": title,
            "status": "started",
            "generated_by": str(pathlib.Path(script).resolve().relative_to(ROOT)).replace("\\", "/"),
            "generated_at": _dt.datetime.now().isoformat(timespec="seconds"),
            "metrics": [], "tables": [], "charts": [], "notes": [], "todo": [],
        }

    def metric(self, label: str, value, unit: str = "", note: str = "", digits: int | None = None):
        value = _clean(value)
        if digits is not None and isinstance(value, float):
            value = round(value, digits)
        self.data["metrics"].append({"label": label, "value": value, "unit": unit, "note": note})

    def table(self, title: str, columns: list[str], rows: list[list]):
        self.data["tables"].append({"title": title, "columns": columns,
                                    "rows": [[_clean(v) for v in r] for r in rows]})

    def table_from_df(self, title: str, df: pd.DataFrame, max_rows: int = 50):
        d = df.head(max_rows).reset_index() if df.index.name else df.head(max_rows)
        self.table(title, [str(c) for c in d.columns], d.values.tolist())

    def bar_chart(self, title: str, labels: list, values: list, y_label: str = "", lo=None, hi=None):
        self.data["charts"].append({"type": "bar", "title": title, "labels": [str(x) for x in labels],
                                    "values": [_clean(v) for v in values], "y_label": y_label,
                                    "lo": None if lo is None else [_clean(v) for v in lo],
                                    "hi": None if hi is None else [_clean(v) for v in hi]})

    def scatter_chart(self, title: str, x, y, x_label: str = "", y_label: str = "", line=None, max_points: int = 400):
        pts = pd.DataFrame({"x": list(x), "y": list(y)}).dropna()
        if len(pts) > max_points:
            pts = pts.sample(max_points, random_state=310)
        self.data["charts"].append({"type": "scatter", "title": title, "x_label": x_label, "y_label": y_label,
                                    "points": [[_clean(a), _clean(b)] for a, b in pts.values.tolist()],
                                    "line": line})

    def line_chart(self, title: str, x, y, x_label: str = "", y_label: str = ""):
        self.data["charts"].append({"type": "line", "title": title, "x_label": x_label, "y_label": y_label,
                                    "labels": [str(v) for v in x], "values": [_clean(v) for v in y]})

    def note(self, text: str):
        self.data["notes"].append(text)

    def todo(self, *items: str):
        self.data["todo"].extend(items)

    def write(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(deep_clean(self.data), indent=1, allow_nan=False), encoding="utf-8")
        print(f"\nWrote {self.path.relative_to(ROOT)}  ({len(self.data['metrics'])} metrics, "
              f"{len(self.data['tables'])} tables, {len(self.data['charts'])} charts)")
