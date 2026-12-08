"""Convert Transparency International's CPI full-results Excel file to data/processed/cpi.csv.

Usage: python -m pipeline.fetch_cpi data/raw/CPI2025_Results.xlsx
Output columns: iso3, country, region, year, score, rank (long format, 2012 onward).
TI publishes the file in 'Strict Open XML' format, which pandas/openpyxl cannot read, so it is
first rewritten to the standard format in memory.
"""
import io
import re
import sys
import zipfile

import pandas as pd

from lib.config import PROCESSED


def _to_transitional(path) -> io.BytesIO:
    zin, buf = zipfile.ZipFile(path), io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            b = zin.read(it.filename)
            if it.filename.endswith((".xml", ".rels")):
                s = re.sub(r"http://purl\.oclc\.org/ooxml/(spreadsheetml|drawingml|officeDocument)/(\w+)",
                           r"http://schemas.openxmlformats.org/\1/2006/\2", b.decode("utf-8"))
                b = s.replace(' conformance="strict"', "").encode("utf-8")
            zout.writestr(it, b)
    buf.seek(0)
    return buf


def parse(path):
    xl = pd.ExcelFile(_to_transitional(path))
    sheet = next(s for s in xl.sheet_names if "timeseries" in s.lower())
    raw = xl.parse(sheet, header=None)
    hdr = next(i for i in range(10) if raw.iloc[i].astype(str).str.fullmatch("ISO3").any())
    df = xl.parse(sheet, header=hdr)
    df.columns = [str(c).strip() for c in df.columns]
    frames = []
    for c in df.columns:
        m = re.fullmatch(r"CPI score (\d{4})", c, flags=re.IGNORECASE)
        if not m:
            continue
        y = m.group(1)
        frames.append(pd.DataFrame({
            "iso3": df["ISO3"], "country": df["Country / Territory"], "region": df["Region"], "year": int(y),
            "score": pd.to_numeric(df[c], errors="coerce"),
            "rank": pd.to_numeric(df.get(f"Rank {y}"), errors="coerce") if f"Rank {y}" in df else None,
        }))
    d = pd.concat(frames).dropna(subset=["iso3", "score"])
    return d[d.year >= 2012].sort_values(["year", "score"], ascending=[True, False])


if __name__ == "__main__":
    d = parse(sys.argv[1])
    PROCESSED.mkdir(parents=True, exist_ok=True)
    d.to_csv(PROCESSED / "cpi.csv", index=False)
    print(d.groupby("year").size().to_string())
