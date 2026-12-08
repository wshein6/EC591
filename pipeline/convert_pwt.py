"""Extract the Penn World Table 11.0 columns the app uses into data/processed/pwt_gdp_pc.csv.

Usage: python -m pipeline.convert_pwt data/raw/pwt110.xlsx
"""
import sys

import pandas as pd

from lib.config import PROCESSED

d = pd.read_excel(sys.argv[1], sheet_name="Data", usecols=["countrycode", "country", "year", "rgdpe", "rgdpo", "pop",
                                                           "emp", "rgdpna", "rnna"])
PROCESSED.mkdir(parents=True, exist_ok=True)
d.to_csv(PROCESSED / "pwt_gdp_pc.csv", index=False)
print(d.shape, d.year.min(), d.year.max())
