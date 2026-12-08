"""Convert the World Bank LPI 2.0 file (Data360, dataset WB_LPI_20, wide CSV) to data/processed/lpi2.csv.

LPI 2.0 (2026) has no overall score or ranking: the World Bank publishes indicators and lets users
rank economies on each one. We keep the six core indicators (connectivity + time for maritime,
aviation and postal), using the median for time measures.

Usage: python -m pipeline.convert_lpi2 data/raw/WB_LPI_20_WIDEF.csv
Output: iso3, economy, indicator, label, unit, higher_is_better, year, value
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data" / "processed" / "lpi2.csv"

# code: (metric, label, unit, higher_is_better)
CORE = {
    "CT_MC": ("_Z", "Maritime connectivity", "partner economies", True),
    "CT_DT_M": ("MD", "Container import dwell time at port", "days (median)", False),
    "AV_PRTN": ("_Z", "Aviation connectivity", "partner economies", True),
    "AV_DT": ("MD", "Air cargo import dwell time", "days (median)", False),
    "PC_B2B": ("_Z", "Postal connectivity (B2B)", "partner economies", True),
    "PO_B2B": ("MD", "B2B postal delivery time", "days (median)", False),
}


def convert(path: str | Path) -> pd.DataFrame:
    raw = pd.read_csv(path)
    years = [c for c in raw.columns if str(c).isdigit()]
    rows = []
    for code, (metric, label, unit, hib) in CORE.items():
        d = raw[(raw.INDICATOR == code) & (raw.METRIC == metric)]
        d = d.melt(id_vars=["REF_AREA", "REF_AREA_LABEL"], value_vars=years, var_name="year", value_name="value")
        d = d.dropna(subset=["value"]).rename(columns={"REF_AREA": "iso3", "REF_AREA_LABEL": "economy"})
        d = d.assign(indicator=code, label=label, unit=unit, higher_is_better=hib, year=d.year.astype(int))
        rows.append(d)
    out = pd.concat(rows)
    out = out[~out.iso3.str.startswith("G_")]   # Data360 groupings (coastal, LLDC, SIDS)
    out = out[["iso3", "economy", "indicator", "label", "unit", "higher_is_better", "year", "value"]]
    return out.sort_values(["indicator", "iso3", "year"])


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "data/raw/WB_LPI_20_WIDEF.csv"
    df = convert(src)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"wrote {OUT} ({len(df)} rows, {df.iso3.nunique()} economies, years {df.year.min()}-{df.year.max()})")
