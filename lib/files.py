"""Read the CSV/Excel files the team supplies or the pipeline writes."""
from __future__ import annotations

import datetime as dt

import pandas as pd

from .config import MANUAL, PROCESSED, RAW, ROOT

# Where to look for a team file, in order. The team's original folder layout
# put Naehal's files in data/processed/; uploads may also land in data/raw/.
SEARCH = [PROCESSED, RAW, MANUAL, ROOT / "data"]


def find(name: str):
    for d in SEARCH:
        p = d / name
        if p.exists():
            return p
    return None


def csv(name: str, **kw) -> pd.DataFrame | None:
    p = find(name)
    if p is None:
        return None
    return pd.read_csv(p, **kw)


def manual(name: str) -> pd.DataFrame:
    """Small tables transcribed from cited documents (always shipped with the app)."""
    return pd.read_csv(MANUAL / name)


def file_date(name: str) -> str:
    p = find(name)
    if p is None:
        return ""
    return dt.date.fromtimestamp(p.stat().st_mtime).isoformat()


def first(*names: str):
    """Return (name, DataFrame) for the first file that exists."""
    for n in names:
        df = csv(n)
        if df is not None:
            return n, df
    return None, None
