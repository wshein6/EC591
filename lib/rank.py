"""Rankings computed from the data: global ('X of N with data') and ASEAN ('X of 11')."""
from __future__ import annotations

import pandas as pd

from .config import ASEAN, name

# World Bank aggregate codes, excluded when the live country list is unavailable.
WB_AGGREGATES = set("""AFE AFW ARB CEB CSS EAP EAR EAS ECA ECS EMU EUU FCS HIC HPC IBD IBT IDA IDB IDX INX LAC LCN LDC
LIC LMC LMY LTE MEA MIC MNA NAC OED OSS PRE PSS PST SAS SSA SSF SST TEA TEC TLA TMN TSA TSS UMC WLD""".split())


def latest(df: pd.DataFrame, iso: str | None = None) -> pd.DataFrame:
    """Most recent non-missing value per economy (each keeps its own year)."""
    d = df.dropna(subset=["value"]).sort_values("year")
    d = d.groupby("iso3", as_index=False).last()
    return d if iso is None else d[d.iso3 == iso]


def ranks(df: pd.DataFrame, economies: set[str] | None, iso: str = "VNM",
          higher_is_better: bool = True, year: int | None = None, same_year: bool = False):
    """Return dict(value, year, global_rank, global_n, asean_rank, asean_n).

    If same_year, rank everybody in `year` (or VNM's latest year). Otherwise each
    economy uses its own latest year, which is noted in captions.
    """
    d = df.dropna(subset=["value"])
    if d.empty or iso not in set(d.iso3):
        return None
    if economies:
        d = d[d.iso3.isin(economies) | d.iso3.isin(ASEAN)]
    else:
        d = d[~d.iso3.isin(WB_AGGREGATES) & (d.iso3.str.len() == 3)]  # also drops 2-letter codes like XD
    if same_year or year is not None:
        y = year or int(d[d.iso3 == iso].year.max())
        d = d[d.year == y]
    else:
        d = latest(d)
    if iso not in set(d.iso3):
        return None
    r = d.set_index("iso3")["value"].rank(ascending=not higher_is_better, method="min")
    a = d[d.iso3.isin(ASEAN)].set_index("iso3")["value"].rank(ascending=not higher_is_better, method="min")
    row = d[d.iso3 == iso].iloc[0]
    return {
        "value": float(row.value), "year": int(row.year),
        "global_rank": int(r[iso]), "global_n": int(r.size),
        "asean_rank": int(a[iso]), "asean_n": int(a.size),
        "asean_missing": [name(c) for c in ASEAN if c not in set(a.index)],
    }


def asean(rk: dict | None) -> str:
    """ASEAN rank out of all 11 members, naming the members with no data (brief: 'ASEAN rank X of 11')."""
    if not rk:
        return "n/a"
    s = f"{rk['asean_rank']} of {len(ASEAN)}"
    miss = rk.get("asean_missing") or []
    if miss:
        s += f" (no data: {', '.join(miss)})"
    return s


def fmt(rk: dict | None) -> str:
    if not rk:
        return "rank n/a"
    return f"{rk['global_rank']} of {rk['global_n']} economies with data · {asean(rk)} in ASEAN"
