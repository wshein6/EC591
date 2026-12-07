"""Seed data/snapshot/wb/ from the team's WDI pull (data/processed/wdi_long.csv).

The app always tries the live World Bank API first; these files are only the
fallback 'last saved copy' for codes the team already downloaded.
"""
import datetime as dt
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
src = ROOT / "data/processed/wdi_long.csv"
out = ROOT / "data/snapshot/wb"
out.mkdir(parents=True, exist_ok=True)
w = pd.read_csv(src)
stamp = dt.date.fromtimestamp(src.stat().st_mtime).isoformat()
for code, d in w.groupby("indicator_code"):
    p = out / f"{code}.csv"
    if p.exists() and "--force" not in sys.argv:
        continue
    d[["iso3", "country", "year", "value"]].dropna().to_csv(p, index=False)
    (out / f"{code}.meta.json").write_text(json.dumps({"accessed": stamp, "code": code, "note": "saved copy from the team's WDI pull (wdi_long.csv)"}))
print("seeded", w.indicator_code.nunique(), "codes")
