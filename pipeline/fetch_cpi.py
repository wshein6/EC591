"""Convert Transparency International's CPI full-results Excel file to data/processed/cpi.csv.

Usage: python -m pipeline.fetch_cpi data/raw/CPI2025_Results.xlsx
Output columns: iso3, country, region, year, score, rank (long format, 2012 onward).
"""
import re
import sys

import pandas as pd

from lib.config import PROCESSED


def parse(path):
    xl = pd.ExcelFile(path)
    frames = []
    for sh in xl.sheet_names:
        raw = pd.read_excel(path, sheet_name=sh, header=None)
        hdr = next((i for i in range(min(10, len(raw))) if raw.iloc[i].astype(str).str.fullmatch("ISO3").any()), None)
        if hdr is None:
            continue
        df = pd.read_excel(path, sheet_name=sh, header=hdr)
        cols = {c: str(c).strip() for c in df.columns}
        df = df.rename(columns=cols)
        score_cols = [c for c in df.columns if re.fullmatch(r"CPI score (\d{4})", c)]
        rank_cols = {re.search(r"(\d{4})", c).group(1): c for c in df.columns if re.fullmatch(r"Rank( \d{4})?", c)}
        if not score_cols and "CPI score" in df.columns:
            year = int(re.search(r"(\d{4})", sh).group(1))
            df = df.rename(columns={"CPI score": f"CPI score {year}"})
            score_cols = [f"CPI score {year}"]
        for c in score_cols:
            y = int(c[-4:])
            out = pd.DataFrame({"iso3": df["ISO3"], "country": df.get("Country / Territory", df.get("Country")),
                                "region": df.get("Region"), "year": y, "score": pd.to_numeric(df[c], errors="coerce")})
            rc = rank_cols.get(str(y)) or ("Rank" if len(score_cols) == 1 and "Rank" in df else None)
            out["rank"] = pd.to_numeric(df[rc], errors="coerce") if rc else None
            frames.append(out)
    d = pd.concat(frames).dropna(subset=["iso3", "score"])
    d = d[d.year >= 2012].drop_duplicates(["iso3", "year"])
    return d.sort_values(["year", "score"], ascending=[True, False])


if __name__ == "__main__":
    d = parse(sys.argv[1])
    PROCESSED.mkdir(parents=True, exist_ok=True)
    d.to_csv(PROCESSED / "cpi.csv", index=False)
    print(d.groupby("year").size())
