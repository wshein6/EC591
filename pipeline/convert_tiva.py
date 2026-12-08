"""Build data/processed/tiva.csv from OECD TiVA 2025 Data Explorer downloads (CSV, 'flat' format).

Usage: python -m pipeline.convert_tiva data/raw/tiva
The folder must hold EXGR_FVA.csv (USD), EXGR_FVASH.csv (% of gross exports) and EXGR_DVAFXSH.csv
(FEXGR_DVA: domestic VA in partners' exports, % of total gross exports), all with COUNTERPART_AREA = W.
Gross exports and domestic VA are derived: EXGR = EXGR_FVA / (EXGR_FVASH/100); EXGR_DVA = EXGR - EXGR_FVA.
'WLD' is added as the sum over all individual TiVA economies.
Output: iso3, year, measure, industry, industry_label, value   (USD values in millions, shares in %)
"""
import sys
from pathlib import Path

import pandas as pd

from lib.config import PROCESSED

LABELS = {
    "_T": "Total", "A01": "Crop and animal production", "A02": "Forestry and logging", "A03": "Fishing and aquaculture",
    "B05_06": "Coal, oil and gas extraction", "B07_08": "Other mining", "B09": "Mining support services",
    "C10T12": "Food, beverages and tobacco", "C13T15": "Textiles, apparel and leather", "C16": "Wood products",
    "C17_18": "Paper and printing", "C19": "Coke and refined petroleum", "C20": "Chemicals", "C21": "Pharmaceuticals",
    "C22": "Rubber and plastics", "C23": "Non-metallic minerals", "C24": "Basic metals", "C25": "Fabricated metals",
    "C26": "Computers, electronics and optical", "C27": "Electrical equipment", "C28": "Machinery n.e.c.",
    "C29": "Motor vehicles", "C30": "Other transport equipment", "C31T33": "Furniture and other manufacturing",
    "D": "Electricity and gas", "E": "Water and waste", "F": "Construction", "G": "Wholesale and retail trade",
    "H49": "Land transport", "H50": "Water transport", "H51": "Air transport", "H52": "Warehousing",
    "H53": "Postal and courier", "I": "Accommodation and food services", "J58T60": "Publishing and broadcasting",
    "J61": "Telecommunications", "J62_63": "IT and information services", "K": "Finance and insurance",
    "L": "Real estate", "M": "Professional and scientific services", "N": "Administrative services",
    "O": "Public administration", "P": "Education", "Q": "Health", "R": "Arts and recreation", "S": "Other services",
}
AGGREGATES = {"APEC", "ASEAN", "EA21", "EU15", "EU27_2020", "EU28", "EU28XEU15", "G20", "MERCOSUR", "NAFTA", "OECD",
              "WXD", "WXOECD"}


def load(folder, name, measure):
    d = pd.read_csv(Path(folder) / f"{name}.csv")
    d = d[d.COUNTERPART_AREA == "W"]
    return pd.DataFrame({"iso3": d.REF_AREA, "year": d.TIME_PERIOD, "industry": d.ACTIVITY,
                         "measure": measure, "value": pd.to_numeric(d.OBS_VALUE, errors="coerce")})


def convert(folder):
    fva, fsh, fwd = (load(folder, "EXGR_FVA", "EXGR_FVA"), load(folder, "EXGR_FVASH", "EXGR_FVASH"),
                     load(folder, "EXGR_DVAFXSH", "EXGR_DVAFXSH"))
    eco = sorted(i for i in fva.iso3.unique() if len(i) == 3 and i not in AGGREGATES)
    k = ["iso3", "year", "industry"]
    m = fva.merge(fsh, on=k, suffixes=("_fva", "_sh"))
    m = m[m.value_sh > 0]
    m["EXGR"] = m.value_fva / (m.value_sh / 100)
    m["EXGR_DVA"] = m.EXGR - m.value_fva
    derived = pd.concat([m[k].assign(measure=c, value=m[c]) for c in ["EXGR", "EXGR_DVA"]])
    d = pd.concat([fva, fsh, fwd, derived]).dropna(subset=["value"])
    keep = (d.industry == "_T") & d.iso3.isin(eco) | (d.iso3 == "VNM") & d.industry.isin(LABELS)
    d = d[keep]
    # World = sum over the individual TiVA economies
    tot = d[(d.industry == "_T") & d.measure.isin(["EXGR", "EXGR_DVA", "EXGR_FVA"])]
    w = tot.pivot_table(index="year", columns="measure", values="value", aggfunc="sum")
    w["EXGR_FVASH"] = w.EXGR_FVA / w.EXGR * 100
    w = w.reset_index().melt(id_vars="year", var_name="measure", value_name="value").assign(iso3="WLD", industry="_T")
    d = pd.concat([d, w])
    d["industry_label"] = d.industry.map(LABELS)
    return d[["iso3", "year", "measure", "industry", "industry_label", "value"]].sort_values(["iso3", "measure", "industry", "year"])


if __name__ == "__main__":
    d = convert(sys.argv[1])
    PROCESSED.mkdir(parents=True, exist_ok=True)
    d.to_csv(PROCESSED / "tiva.csv", index=False)
    print(d.groupby("measure").size().to_string(), "\neconomies:", d.iso3.nunique(), "years:", d.year.min(), d.year.max())
