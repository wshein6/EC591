"""Fetch OECD TiVA 2025 indicators from the OECD Data Explorer SDMX API.

Writes:
  data/processed/tiva.csv            iso3, year, measure, industry, industry_label, value
  data/processed/tiva_fva_origin.csv origin, industry, year, value   (Vietnam's FVA by source economy)

The dataflow and dimension order are discovered at run time, because OECD renames them between editions.
If this fails, download the same indicators by hand from data-explorer.oecd.org (TiVA, principal indicators)
and save them in the same long format.
"""
import io
import sys
import xml.etree.ElementTree as ET

import pandas as pd
import requests

from lib.config import PROCESSED

BASE = "https://sdmx.oecd.org/public/rest"
NS = {"s": "http://www.sdmx.org/resources/sdmxml/schemas/v2_1/structure",
      "c": "http://www.sdmx.org/resources/sdmxml/schemas/v2_1/common"}
MEASURES = ["EXGR", "EXGR_DVA", "EXGR_FVA", "EXGR_FVASH", "EXGR_DVASH", "EXGR_DVAFXSH"]
H = {"User-Agent": "vietnam-country-app/1.0"}


def find_flow():
    r = requests.get(f"{BASE}/dataflow/all", timeout=120, headers=H)
    r.raise_for_status()
    root = ET.fromstring(r.content)
    best = None
    for f in root.iter(f"{{{NS['s']}}}Dataflow"):
        fid, ag, ver = f.get("id"), f.get("agencyID"), f.get("version")
        nm = " ".join(n.text or "" for n in f.findall("c:Name", NS))
        if "TIVA" in fid.upper() and ("MAIN" in fid.upper() or "principal" in nm.lower()):
            best = (ag, fid, ver, nm)
    if not best:
        raise RuntimeError("TiVA principal-indicators dataflow not found")
    return best


def dims(ag, fid, ver):
    r = requests.get(f"{BASE}/dataflow/{ag}/{fid}/{ver}", params={"references": "datastructure"}, timeout=120, headers=H)
    r.raise_for_status()
    root = ET.fromstring(r.content)
    ds = [(int(d.get("position")), d.get("id")) for d in root.iter(f"{{{NS['s']}}}Dimension")]
    return [d for _, d in sorted(ds)]


def get(ag, fid, ver, order, sel):
    key = ".".join("+".join(sel[d]) if d in sel else "" for d in order)
    url = f"{BASE}/data/{ag},{fid},{ver}/{key}"
    r = requests.get(url, params={"startPeriod": 2005, "dimensionAtObservation": "AllDimensions",
                                  "format": "csvfilewithlabels"}, timeout=600, headers=H)
    r.raise_for_status()
    return pd.read_csv(io.StringIO(r.text))


def main():
    ag, fid, ver, nm = find_flow()
    print("dataflow:", ag, fid, ver, nm)
    order = dims(ag, fid, ver)
    print("dimensions:", order)
    mdim = next(d for d in order if "MEASURE" in d and "UNIT" not in d)
    adim = next(d for d in order if d in ("ACTIVITY", "IND", "INDUSTRY"))
    rdim = next(d for d in order if d in ("REF_AREA", "COU", "COUNTRY"))
    cdim = next((d for d in order if d in ("COUNTERPART_AREA", "PAR", "PARTNER")), None)
    tot = {mdim: MEASURES, adim: ["_T"]}
    vn = {mdim: MEASURES, rdim: ["VNM"]}
    if cdim:
        tot[cdim] = ["W"]
        vn[cdim] = ["W"]
    a = get(ag, fid, ver, order, tot)
    b = get(ag, fid, ver, order, vn)
    raw = pd.concat([a, b]).drop_duplicates()
    lab = next((c for c in raw.columns if c.lower() in (adim.lower() + " label", "economic activity")), None)
    out = pd.DataFrame({"iso3": raw[rdim], "year": raw["TIME_PERIOD"], "measure": raw[mdim],
                        "industry": raw[adim], "industry_label": raw[lab] if lab else raw[adim],
                        "value": raw["OBS_VALUE"]})
    PROCESSED.mkdir(parents=True, exist_ok=True)
    out.to_csv(PROCESSED / "tiva.csv", index=False)
    print("tiva.csv:", out.shape)
    if cdim:
        try:
            o = get(ag, fid, ver, order, {mdim: ["EXGR_FVA"], rdim: ["VNM"], adim: ["_T", "C26"]})
            o = pd.DataFrame({"origin": o[cdim], "industry": o[adim], "year": o["TIME_PERIOD"], "value": o["OBS_VALUE"]})
            o = o[~o.origin.isin(["W", "WLD", "VNM"])]
            o.to_csv(PROCESSED / "tiva_fva_origin.csv", index=False)
            print("tiva_fva_origin.csv:", o.shape)
        except Exception as e:
            print("origin breakdown not available in this dataflow:", e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
