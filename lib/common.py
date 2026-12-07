"""Helpers shared by the section modules."""
from __future__ import annotations

import pandas as pd

from . import apis
from .config import ASEAN, FOCUS, REGION, WORLD, name

HS_SECTIONS = [
    "01-05_Animal", "06-15_Vegetable", "16-24_FoodProd", "25-26_Minerals", "27-27_Fuels",
    "28-38_Chemicals", "39-40_PlastiRub", "41-43_HidesSkin", "44-49_Wood", "50-63_TextCloth",
    "64-67_Footwear", "68-71_StoneGlas", "72-83_Metals", "84-85_MachElec", "86-89_Transport",
    "90-99_Miscellan",
]
END_USE = {"UNCTAD-SoP1": "Raw materials", "UNCTAD-SoP2": "Intermediate goods",
           "UNCTAD-SoP3": "Consumer goods", "UNCTAD-SoP4": "Capital goods"}


def pick(df: pd.DataFrame, isos, start=None, end=None) -> pd.DataFrame:
    d = df[df.iso3.isin(list(isos))]
    if start:
        d = d[d.year >= start]
    if end:
        d = d[d.year <= end]
    return d


def last(df: pd.DataFrame, iso: str = FOCUS):
    """(value, year) of the latest non-missing observation, or (None, None)."""
    d = df[(df.iso3 == iso)].dropna(subset=["value"]).sort_values("year")
    if d.empty:
        return None, None
    return float(d.value.iloc[-1]), int(d.year.iloc[-1])


def at(df: pd.DataFrame, iso: str, year: int):
    d = df[(df.iso3 == iso) & (df.year == year)]
    return None if d.empty else float(d.value.iloc[0])


def first_from(df: pd.DataFrame, iso: str, year: int):
    """First observation at or after `year`: (value, year)."""
    d = df[(df.iso3 == iso) & (df.year >= year)].dropna(subset=["value"]).sort_values("year")
    if d.empty:
        return None, None
    return float(d.value.iloc[0]), int(d.year.iloc[0])


def asean_avg(df: pd.DataFrame) -> pd.DataFrame:
    """Simple average across ASEAN members with data, by year."""
    d = df[df.iso3.isin(ASEAN)].groupby("year", as_index=False)["value"].mean()
    d["iso3"] = "ASEAN"
    d["country"] = "ASEAN average"
    return d


def economies_or_none():
    e = apis.economies()
    return e or None


def wide_label(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["economy"] = d.iso3.map(name)
    return d


def fmt_usd_bn(v):
    return f"US${v:,.1f} bn"


SERIES_GROUP = [FOCUS, REGION, WORLD]
