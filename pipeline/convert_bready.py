"""Convert the World Bank B-READY 2025 'PILLAR-TOPIC-SCORES' workbook into data/processed/bready_2025.csv.

Usage: python -m pipeline.convert_bready data/raw/01_B-READY-2025-PILLAR-TOPIC-SCORES.xlsx
Output (long): iso3, economy, pillar, topic, score
  - topic blank            -> overall pillar score (Regulatory Framework / Public Services / Operational Efficiency)
  - pillar == "Overall"    -> overall topic score (e.g. Business Insolvency)
  - pillar and topic given -> the topic's score on that pillar
"""
import re
import sys

import pandas as pd

from lib.config import PROCESSED

PILLARS = {1: "Regulatory Framework", 2: "Public Services", 3: "Operational Efficiency"}


def convert(path):
    rows = []
    p = pd.read_excel(path, sheet_name="00_B-READY_Pillar_Score")
    p.columns = [re.sub(r"\s+", " ", str(c)).strip() for c in p.columns]
    for c in p.columns[2:]:
        k = int(re.search(r"Pillar (\d)", c).group(1))
        rows += [{"iso3": r["Economy Code"], "economy": r["Economy"], "pillar": PILLARS[k], "topic": "",
                  "score": r[c]} for _, r in p.iterrows()]
    for sh in pd.ExcelFile(path).sheet_names:
        m = re.match(r"\d\d_(.+)", sh)
        if not m or sh.startswith("00_"):
            continue
        raw = pd.read_excel(path, sheet_name=sh, header=None)
        hdr = raw.iloc[3].astype(str).str.strip()
        data = raw.iloc[4:].dropna(subset=[1])
        topic_col = next(i for i, h in enumerate(hdr) if h.endswith(" Overall") and not h.startswith(("Pillar", "Category", "Subcategory")))
        topic = hdr[topic_col].replace(" Overall", "")
        for _, r in data.iterrows():
            rows.append({"iso3": r[1], "economy": r[0], "pillar": "Overall", "topic": topic, "score": r[topic_col]})
            for i, h in enumerate(hdr):
                mm = re.fullmatch(r"Pillar (\d) Overall", h)
                if mm:
                    rows.append({"iso3": r[1], "economy": r[0], "pillar": PILLARS[int(mm.group(1))], "topic": topic,
                                 "score": r[i]})
    d = pd.DataFrame(rows)
    d["score"] = pd.to_numeric(d.score, errors="coerce")
    return d.dropna(subset=["score"])


if __name__ == "__main__":
    d = convert(sys.argv[1])
    PROCESSED.mkdir(parents=True, exist_ok=True)
    d.to_csv(PROCESSED / "bready_2025.csv", index=False)
    print(d.groupby(["pillar"]).size(), d.iso3.nunique(), "economies")
