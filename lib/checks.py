"""'Data checks' for the team: expectations in the spec doc vs what the data show."""
from __future__ import annotations

import pandas as pd

from . import apis, files, rank
from .common import HS_SECTIONS, last
from .config import FOCUS


def _row(section, item, expected, computed, ok):
    status = "no data yet" if ok is None else ("matches" if ok else "DIFFERS — use the data")
    return {"Section": section, "Check": item, "Expected (spec doc)": expected, "Data show": computed, "Status": status}


def _safe(fn):
    try:
        return fn()
    except Exception as e:  # a failing check should not break the page
        return [_row("?", fn.__name__, "", f"error: {e}", None)]


def s1():
    out = []
    v, y = last(apis.wdi("SP.POP.TOTL"))
    out.append(_row("1.1", "Population", "about 100 million", f"{v / 1e6:.1f} m ({y})" if v else "n/a",
                    None if v is None else 95e6 < v < 105e6))
    v, y = last(apis.wdi("NY.GNP.PCAP.CD"))
    out.append(_row("1.1", "GNI per capita (Atlas)", "$4,970 vs $4,636 threshold (FY2027)",
                    f"US${v:,.0f} ({y})" if v else "n/a", None if v is None else v > 4636))
    from .sections.s1 import _hdr, _hdr_long
    h = _hdr()
    if h is not None:
        rk = rank.ranks(_hdr_long(h, "hdi")[lambda x: x.iso3.str.len() == 3], None, FOCUS, same_year=True)
        out.append(_row("1.3", "HDI value and rank", "0.769 in 2025; 96 of 193",
                        f"{rk['value']:.3f} ({rk['year']}); computed {rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
                        None if not rk else abs(rk["value"] - 0.769) < 0.002 and rk["global_rank"] == 96))
    else:
        out.append(_row("1.3", "HDI value and rank", "0.769 in 2025; 96 of 193", "HDR file not loaded", None))
    return out


def s2():
    out = []
    g = apis.wdi("NY.GDP.MKTP.KD.ZG")
    v, y = last(g)
    out.append(_row("2.1", "Real GDP growth, latest", "8.02% in 2025 (NSO)", f"{v:.2f}% ({y}, WDI)" if v else "n/a",
                    None if v is None or y != 2025 else abs(v - 8.02) < 0.3))
    v, y = last(apis.wdi("NY.GDP.MKTP.CD"))
    out.append(_row("2.1", "GDP, latest", "about US$514 bn in 2025 (NSO)", f"US${v / 1e9:,.0f} bn ({y}, WDI)" if v else "n/a",
                    None if v is None or y != 2025 else abs(v / 1e9 - 514) < 25))
    p = apis.pip([FOCUS], 2.15, 2017)
    if len(p) and "headcount" in p:
        p = p.sort_values("reporting_year" if "reporting_year" in p else "year")
        yc = "reporting_year" if "reporting_year" in p else "year"
        a, b = p.iloc[0], p.iloc[-1]
        out.append(_row("2.2", "Poverty at $2.15", "about 44% (1992) to about 1% (2022)",
                        f"{a.headcount * 100:.1f}% ({int(a[yc])}) → {b.headcount * 100:.1f}% ({int(b[yc])})",
                        abs(a.headcount * 100 - 44) < 5 and b.headcount * 100 < 2.5))
    else:
        out.append(_row("2.2", "Poverty at $2.15", "about 44% (1992) to about 1% (2022)", "PIP not loaded", None))
    v, y = last(apis.wdi("SI.POV.GINI"))
    out.append(_row("2.2", "Gini", "mid-0.30s (35–36)", f"{v:.1f} ({y})" if v else "n/a",
                    None if v is None else 33 <= v <= 38))
    b = files.csv("bready_2025.csv")
    if b is not None:
        oe = b[b.pillar.str.contains("Operational") & b.topic.isna()].rename(columns={"score": "value"}).assign(year=2025)
        rk = rank.ranks(oe, None, FOCUS)
        out.append(_row("2.3", "B-READY operational efficiency", "70.44; 16 of 101",
                        f"{rk['value']:.2f}; computed {rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
                        None if not rk else round(rk["value"], 2) == 70.44 and rk["global_rank"] == 16))
        t = b[(b.iso3 == FOCUS) & (b.pillar == "Overall")].set_index("topic").score
        if {"Business Insolvency", "Market Competition"} <= set(t.index):
            out.append(_row("2.3", "B-READY insolvency / market competition", "35.7 / 47.6",
                            f"{t['Business Insolvency']:.1f} / {t['Market Competition']:.1f}",
                            round(t["Business Insolvency"], 1) == 35.7 and round(t["Market Competition"], 1) == 47.6))
    else:
        out.append(_row("2.3", "B-READY operational efficiency", "70.44; 16 of 101", "B-READY file not loaded", None))
    c = files.csv("cpi.csv")
    if c is not None:
        rk = rank.ranks(c[c.year == c.year.max()].rename(columns={"score": "value"}), None, FOCUS)
        out.append(_row("2.5", "CPI 2025", "score 41; 81 of 182",
                        f"{rk['value']:.0f}; computed {rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
                        None if not rk else rk["value"] == 41 and rk["global_rank"] == 81))
    else:
        out.append(_row("2.5", "CPI 2025", "score 41; 81 of 182", "CPI file not loaded", None))
    from .sections.s2 import lpi_wdi
    ov = lpi_wdi("LP.LPI.OVRL.XQ")
    rk = rank.ranks(ov, apis.economies() or None, FOCUS, same_year=True) if len(ov) else None
    out.append(_row("2.6", "LPI 2023", "3.3; 43 of 139",
                    f"{rk['value']:.2f} ({rk['year']}); computed {rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
                    None if not rk else round(rk["value"], 1) == 3.3 and rk["global_rank"] == 43))
    l2 = files.csv("lpi2.csv")
    if l2 is None:
        out.append(_row("2.6", "LPI 2.0 rank", "compute Vietnam's LPI 2.0 rank", "LPI 2.0 file not loaded", None))
    else:
        mc = l2[l2.indicator == "CT_MC"]
        rk2 = rank.ranks(mc, apis.economies() or None, FOCUS, same_year=True)
        out.append(_row("2.6", "LPI 2.0 rank", "compute Vietnam's LPI 2.0 rank (one rank)",
                        "No overall score in LPI 2.0; ranked per core indicator instead"
                        + (f" (maritime connectivity {rk2['global_rank']} of {rk2['global_n']})" if rk2 else ""),
                        False))
    return out


def s3():
    out = []
    v, y = last(apis.wdi("NE.TRD.GNFS.ZS"))  # noqa
    out.append(_row("3.1", "Trade openness", "~150–180%+ in recent years", f"{v:.0f}% ({y})" if v else "n/a",
                    None if v is None else 145 <= v <= 200))
    gx, gm = apis.wdi("BX.GSR.MRCH.CD"), apis.wdi("BM.GSR.MRCH.CD")
    sx, sm = apis.wdi("BX.GSR.NFSV.CD"), apis.wdi("BM.GSR.NFSV.CD")
    a, ya = last(gx); b, _ = last(gm); c, yc = last(sx); d, _ = last(sm)
    if a and b and c and d:
        out.append(_row("3.2", "Goods surplus, services deficit", "goods surplus; services deficit",
                        f"goods {(a - b) / 1e9:+.1f} bn ({ya}); services {(c - d) / 1e9:+.1f} bn ({yc})",
                        a > b and c < d))
    for f, exp in [("top15_exports_2023.csv", "United States"), ("top15_imports_2023.csv", "China")]:
        t = files.csv(f)
        out.append(_row("3.4", f"Top partner in {f}", exp, t.partner_name.iloc[0] if t is not None else "n/a",
                        None if t is None else t.partner_name.iloc[0] == exp))
    ps = files.csv("product_shares_vnm.csv")
    if ps is not None:
        e = ps[(ps.flow == "exports") & (ps.year == ps.year.max())]
        me = e[e.product_code == "84-85_MachElec"]
        hs = e[e.product_code.isin(HS_SECTIONS)]
        if len(me):
            out.append(_row("3.3", "product_shares_vnm.csv 'share' column", "share of each flow's total",
                            f"the file divides by the sum of all {len(e)} overlapping groups, so Mach & Elec shows "
                            f"{me.share.iloc[0] * 100:.0f}%; over the 16 HS sections it is "
                            f"{me.value_usd.iloc[0] / hs.value_usd.sum() * 100:.0f}%. The app recomputes.", False))
    gp = files.csv("gravity_panel_vnm.csv")
    if gp is not None:
        n = int(gp.ln_dist.notna().sum())
        out.append(_row("3.7", "Gravity sample", "partners with GDP and distance",
                        f"{n} of {len(gp)} partners have a distance in the file; distances are approximate", n >= 30))
    return out


def s4():
    out = []
    r = files.csv("rca_dynamics_vnm_2013_2022.csv")
    if r is not None:
        r = r.set_index("product_name")
        out.append(_row("4.2", "Mach & elec RCA", "gains", f"{r.loc['Mach and Elec', 'rca_2013']} → "
                        f"{r.loc['Mach and Elec', 'rca_2022']}", r.loc["Mach and Elec", "delta"] > 0))
        out.append(_row("4.2", "Footwear / textiles RCA", "still high even if delta is negative",
                        f"footwear {r.loc['Footwear', 'rca_2022']}, textiles {r.loc['Textiles and Clothing', 'rca_2022']}",
                        r.loc["Footwear", "rca_2022"] > 1 and r.loc["Textiles and Clothing", "rca_2022"] > 1))
        out.append(_row("4.2", "Fuels RCA", "loss", f"{r.loc['Fuels', 'rca_2013']} → {r.loc['Fuels', 'rca_2022']}",
                        r.loc["Fuels", "delta"] < 0))
    return out


def s5():
    out = []
    t = files.csv("tiva.csv")
    if t is None:
        return [_row("5.1–5.2", "Foreign content / participation", "48.5% FVA, 60.2% participation (2022)",
                     "TiVA file not loaded", None)]
    tot = t[(t.iso3 == FOCUS) & t.industry.astype(str).isin(["_T", "DTOTAL", "TOTAL"])]
    b = tot[(tot.measure == "EXGR_FVASH") & (tot.year == 2022)].value
    f = tot[(tot.measure == "EXGR_DVAFXSH") & (tot.year == 2022)].value
    if len(b):
        out.append(_row("5.1", "Foreign content share 2022", "48.5% (WTO TPR 2026)", f"{b.iloc[0]:.1f}%",
                        abs(b.iloc[0] - 48.5) < 1.5))
    if len(b) and len(f):
        out.append(_row("5.2", "Participation 2022", "60.2% (backward 48.5 + forward 11.7)",
                        f"{b.iloc[0] + f.iloc[0]:.1f}% (forward {f.iloc[0]:.1f}%)", abs(b.iloc[0] + f.iloc[0] - 60.2) < 2))
    ind = t[(t.iso3 == FOCUS) & (t.measure == "EXGR_FVASH") & ~t.industry.astype(str).isin(["_T", "DTOTAL", "TOTAL"])]
    ex = t[(t.iso3 == FOCUS) & (t.measure == "EXGR") & ~t.industry.astype(str).isin(["_T", "DTOTAL", "TOTAL"])]
    if len(ind) and len(ex):
        yr = int(ind.year.max())
        e = ex[ex.year == yr].set_index("industry").value
        big = e[e >= 0.01 * e.sum()].index
        i = ind[(ind.year == yr) & ind.industry.isin(big)].sort_values("value", ascending=False)
        if len(i):
            top = i.iloc[0]
            label = str(top.get("industry_label", top.industry)) if "industry_label" in i else str(top.industry)
            out.append(_row("5.4", f"Most import-dependent industry {yr}", "Electronics (C26) has the highest foreign content",
                            f"{label} {top.value:.1f}%" + ("" if top.industry == "C26" else
                            f"; electronics {i[i.industry == 'C26'].value.iloc[0]:.1f}%" if (i.industry == "C26").any() else ""),
                            top.industry == "C26"))
    return out


def s6():
    from .sections.s6 import fdi_ratio
    df, _ = fdi_ratio()
    d = df[(df.iso3 == FOCUS) & (df.year >= 2010)]
    if d.empty:
        return [_row("6.1", "FDI inflows", "about 4–5% of GDP since 2010", "n/a", None)]
    return [_row("6.1", "FDI inflows", "about 4–5% of GDP since 2010; 4.3% in 2025",
                 f"{d.value.min():.1f}–{d.value.max():.1f}% ({int(d.year.min())}–{int(d.year.max())}); "
                 f"latest {d.sort_values('year').value.iloc[-1]:.1f}%", 3.5 <= d.value.mean() <= 5.5)]


def all_checks() -> pd.DataFrame:
    rows = []
    for fn in [s1, s2, s3, s4, s5, s6]:
        rows.extend(_safe(fn))
    return pd.DataFrame(rows)
