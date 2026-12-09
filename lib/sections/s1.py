"""Section 1 · Country profile (Anjali's spec)."""
from __future__ import annotations

import re

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from .. import apis, files, rank
from ..common import last, pick
from ..config import ASEAN, FOCUS, REGION, color, name
from ..ui import Block, line, missing

SEA = ["VNM", "THA", "MYS", "IDN", "PHL", "KHM", "LAO", "MMR", "SGP", "BRN", "TLS"]


# ------------------------------------------------------------------ 1.1
def fact_card() -> list[Block]:
    vals = {}
    for code in ["AG.SRF.TOTL.K2", "SP.POP.TOTL", "SP.URB.TOTL.IN.ZS", "NY.GNP.PCAP.CD"]:
        vals[code] = last(apis.wdi(code))
    c = apis.countries()
    inc = c.loc[c.iso3 == FOCUS, "income"]
    income = inc.iloc[0] if len(inc) else "n/a"
    f = files.manual("country_facts.csv").set_index("field")["value"]

    def v(code, fmt):
        x, y = vals[code]
        return (fmt.format(x) + f" ({y})") if x is not None else "n/a"

    rows = [
        ("Capital", f["Capital"]), ("Largest city", f["Largest city"]),
        ("Area", v("AG.SRF.TOTL.K2", "{:,.0f} km²")),
        ("Population", v("SP.POP.TOTL", "{:,.0f}")),
        ("Urban population", v("SP.URB.TOTL.IN.ZS", "{:.1f}%")),
        ("Official language", f["Official language"]), ("Political system", f["Political system"]),
        ("Provinces and cities", f["Provinces and cities"]), ("Currency", f["Currency"]),
        ("Income group (World Bank)", income),
        ("GNI per capita, Atlas method", v("NY.GNP.PCAP.CD", "US${:,.0f}")),
    ]
    table = pd.DataFrame(rows, columns=["Fact", "Value"])
    pop, py = vals["SP.POP.TOTL"]
    gni, gy = vals["NY.GNP.PCAP.CD"]
    take = (f"Population {pop / 1e6:.1f} million ({py}). " if pop else "") + \
        (f"GNI per capita US${gni:,.0f} ({gy}); World Bank income group: {income}." if gni else "")

    fig = go.Figure(go.Choropleth(
        locations=SEA, z=[1 if i == FOCUS else 0 for i in SEA], text=[name(i) for i in SEA],
        colorscale=[[0, "#DADDE2"], [1, "#C8102E"]], showscale=False, marker_line_color="white",
        hovertemplate="%{text}<extra></extra>",
    ))
    fig.update_geos(scope="asia", projection_type="mercator", lonaxis_range=[90, 130], lataxis_range=[-11, 28],
                    showcountries=True, countrycolor="white", showland=True, landcolor="#F1F2F4",
                    showocean=True, oceancolor="#EAF2F8", showframe=False)
    fig.update_layout(height=420, margin=dict(l=0, r=0, t=10, b=0))
    return [
        Block(title="1.1 Vietnam at a glance", table=table, takeaway=take,
              source="Source: World Bank WDI (AG.SRF.TOTL.K2, SP.POP.TOTL, SP.URB.TOTL.IN.ZS, NY.GNP.PCAP.CD) and "
                     "country classifications, live; text facts: WTO Trade Policy Review of Viet Nam 2026, CIA World "
                     "Factbook, National Assembly Resolution 202/2025/QH15. "
                     + apis.stamp("SP.POP.TOTL").split("; ", 1)[-1],
              footnote="Income group comes live from the World Bank classification (FY2027 classifies Vietnam as "
                       "upper-middle income from 1 July 2026)."),
        Block(title="Vietnam in Southeast Asia", fig=fig,
              footnote="National outlines only: boundary files still show the old 63 provinces.",
              source="Map: Plotly/Natural Earth national boundaries."),
    ]


# ------------------------------------------------------------------ 1.2
def _pwt():
    for n in ["pwt110.xlsx", "pwt1100.xlsx", "pwt110.csv", "pwt_gdp_pc.csv"]:
        p = files.find(n)
        if p is None:
            continue
        d = pd.read_excel(p, sheet_name="Data") if p.suffix == ".xlsx" else pd.read_csv(p)
        if {"countrycode", "rgdpe", "pop"} <= set(d.columns):
            d = d.rename(columns={"countrycode": "iso3"})
            d["value"] = d.rgdpe / d["pop"]
            return d[["iso3", "year", "value"]].dropna(), n
    return None, None


def history(peers: list[str]) -> list[Block]:
    blocks = []
    ev = files.manual("events.csv")
    pwt, pname = _pwt()
    if pwt is not None:
        d = pwt[pwt.iso3 == FOCUS]
        d = d[d.year >= 1970]
        ytitle = "Real GDP per capita, 2021 PPP US$ (log scale)"
        src = f"Source: Penn World Table 11.0 (Feenstra, Inklaar & Timmer), rgdpe / pop, expenditure-side real GDP at chained 2021 PPPs ({pname})."
        note = ""
    else:
        d = apis.wdi("NY.GDP.PCAP.KD")
        d = d[d.iso3 == FOCUS]
        ytitle = "Real GDP per capita, constant 2015 US$ (log scale)"
        src = apis.stamp("NY.GDP.PCAP.KD")
        note = ("Penn World Table 11.0 file not yet uploaded (needs data/raw/pwt110.xlsx), so this uses WDI, which "
                "starts later. ")
    if d.empty:
        blocks.append(missing("1.2 Historical trajectory", "No GDP per capita series available."))
    else:
        d = d.assign(iso3=FOCUS).sort_values("year")
        fig = line(d, ytitle=ytitle, log=True)
        ymax = d.value.max()
        for i, r in enumerate(ev.itertuples()):
            if r.year < d.year.min() or r.year > d.year.max() + 1:
                continue
            fig.add_vline(x=r.year, line_dash="dot", line_color="#999")
            fig.add_annotation(x=r.year, y=np.log10(ymax) * (1.0 - 0.025 * (i % 4)), yref="y", text=r.label,
                               showarrow=False, textangle=-90, xanchor="right", font=dict(size=10, color="#555"))
        fig.update_layout(height=520, showlegend=False)
        x0 = d[d.year >= 1986].iloc[0]
        x1 = d.iloc[-1]
        mult = x1.value / x0.value
        blocks.append(Block(
            title=f"1.2 Real income per person rose {mult:.1f}× between {int(x0.year)} and {int(x1.year)}",
            fig=fig, data=d, source=src, footnote=note + "Dotted lines mark the events listed in the team's "
            "timeline (WTO Trade Policy Review 2026; World Bank Viet Nam overview).",
            takeaway=f"Real GDP per capita grew about {(mult ** (1 / (x1.year - x0.year)) - 1) * 100:.1f}% a year "
                     f"from {int(x0.year)} to {int(x1.year)}."))

    # sectors
    sec = {"Agriculture": "NV.AGR.TOTL.ZS", "Industry (incl. construction)": "NV.IND.TOTL.ZS",
           "Services": "NV.SRV.TOTL.ZS"}
    pal = {"Agriculture": "#0F8B8D", "Industry (incl. construction)": "#C8102E", "Services": "#1F3A68"}
    fig = go.Figure()
    rows = []
    for lab, code in sec.items():
        x = apis.wdi(code)
        x = x[x.iso3 == FOCUS].sort_values("year")
        if x.empty:
            continue
        rows.append(x.assign(sector=lab))
        fig.add_trace(go.Scatter(x=x.year, y=x.value, name=lab, stackgroup="one", mode="lines",
                                 line=dict(width=0.5, color=pal[lab])))
    mf = apis.wdi("NV.IND.MANF.ZS")
    mf = mf[mf.iso3 == FOCUS].sort_values("year")
    if len(mf):
        fig.add_trace(go.Scatter(x=mf.year, y=mf.value, name="of which manufacturing (line)",
                                 line=dict(color="#000", dash="dash", width=2)))
        rows.append(mf.assign(sector="Manufacturing"))
    if rows:
        fig.update_layout(xaxis_title="Year", yaxis_title="Value added, % of GDP")
        allr = pd.concat(rows)
        ag = allr[allr.sector == "Agriculture"].sort_values("year")
        blocks.append(Block(
            title=f"From farms to factories: agriculture fell from {ag.value.iloc[0]:.0f}% to {ag.value.iloc[-1]:.0f}% "
                  f"of GDP", fig=fig, data=allr[["iso3", "year", "sector", "value"]],
            source="Source: World Bank WDI, NV.AGR.TOTL.ZS, NV.IND.TOTL.ZS, NV.IND.MANF.ZS, NV.SRV.TOTL.ZS; "
                   + apis.stamp("NV.AGR.TOTL.ZS").split("; ", 1)[-1],
            footnote="Shares need not sum to 100% because taxes less subsidies on products are excluded.",
            takeaway=(f"Manufacturing rose from {mf.value.iloc[0]:.0f}% ({int(mf.year.iloc[0])}) to "
                      f"{mf.value.iloc[-1]:.0f}% of GDP ({int(mf.year.iloc[-1])})." if len(mf) else "")))

    g = apis.wdi("NY.GDP.MKTP.KD.ZG")
    g = g[g.iso3 == FOCUS]
    if len(g):
        ph = files.manual("phases.csv")
        rows = []
        for r in ph.itertuples():
            s = g[(g.year >= r.start) & (g.year <= r.end)]
            if len(s):
                rows.append({"Phase": r.phase, "Years": f"{int(s.year.min())}–{int(s.year.max())}",
                             "Average real GDP growth, %": round(s.value.mean(), 1), "Years with data": len(s)})
        t = pd.DataFrame(rows)
        blocks.append(Block(title="Average real growth by development phase", table=t,
                            source=apis.stamp("NY.GDP.MKTP.KD.ZG"),
                            footnote="Simple average of annual growth rates; WDI growth for Vietnam starts in the "
                                     "mid-1980s, so the first phase may be partly covered.",
                            takeaway="Growth averaged " + ", ".join(f"{r['Average real GDP growth, %']}% in {r['Years']}"
                                                                    for r in rows) + "."))
    return blocks


# ------------------------------------------------------------------ 1.3
def _hdr():
    p = files.find("hdr_composite.csv") or files.find("HDR26_Composite_indices_complete_time_series.csv")
    if p is None:
        return None
    return pd.read_csv(p, encoding="latin-1")


def _hdr_long(h: pd.DataFrame, var: str) -> pd.DataFrame:
    cols = [c for c in h.columns if re.fullmatch(fr"{var}_(\d{{4}})", c)]
    d = h[["iso3", "country"] + cols].melt(id_vars=["iso3", "country"], var_name="k", value_name="value")
    d["year"] = d.k.str[-4:].astype(int)
    return d.drop(columns="k").dropna(subset=["value"])


SHORT = {"Life expectancy at birth, years": ("life expectancy", " years"),
         "Adult literacy rate, %": ("adult literacy", "%"),
         "Secondary gross enrolment, %": ("secondary enrolment", "%"),
         "Tertiary gross enrolment, %": ("tertiary enrolment", "%"),
         "Expected years of schooling": ("expected years of schooling", " years"),
         "Mean years of schooling": ("mean years of schooling", " years")}


def _join(xs: list[str]) -> str:
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _vs_region_takeaway(comps) -> str:
    """Name both sides: where Vietnam is above and below the EAP average, with the numbers for the gaps below."""
    above, below = [], []
    for lab, v, _, r, _, _ in comps:
        if r is None:
            continue
        nm, unit = SHORT.get(lab, (lab.split(",")[0].lower(), ""))
        if v >= r:
            above.append(nm)
        else:
            below.append(f"{nm} ({v:.0f}% vs {r:.0f}%)" if unit == "%" else f"{nm} ({v:.1f} vs {r:.1f}{unit})")
    if not above and not below:
        return ""
    if above and below:
        return f"Vietnam is above the regional average on {_join(above)}, but below it on {_join(below)}."
    if above:
        return f"Vietnam is at or above the regional average on {_join(above)}."
    return f"Vietnam is below the regional average on {_join(below)}."


def human_dev(peers: list[str]) -> list[Block]:
    h = _hdr()
    blocks = []
    if h is None:
        blocks.append(missing("1.3 Human Development Index",
                              "Needs the UNDP HDR 2026 composite indices time series (data/raw/hdr_composite.csv). "
                              "Run `python pipeline/fetch_hdr.py`, or download it from "
                              "hdr.undp.org/data-center/documentation-and-downloads."))
    else:
        hdi = _hdr_long(h, "hdi")
        eap = h[h.country.str.contains("East Asia and the Pacific", case=False, na=False)]
        eap_iso = eap.iso3.iloc[0] if len(eap) else None
        d = hdi[hdi.iso3.isin([FOCUS, *peers] + ([eap_iso] if eap_iso else []))].copy()
        if eap_iso:
            d.loc[d.iso3 == eap_iso, "iso3"] = REGION
        fig = line(d, ytitle="Human Development Index (0–1)")
        countries_only = hdi[hdi.iso3.str.len() == 3]
        rk = rank.ranks(countries_only, None, FOCUS, same_year=True)
        v0 = hdi[(hdi.iso3 == FOCUS)].sort_values("year").iloc[0]
        tk = (f"HDI {rk['value']:.3f} in {rk['year']}, up from {v0.value:.3f} in {int(v0.year)}. "
              f"Rank {rk['global_rank']} of {rk['global_n']} (computed); ASEAN {rank.asean(rk)}."
              if rk else "")
        blocks.append(Block(
            title=f"1.3 Vietnam's HDI rose from {v0.value:.3f} to {rk['value']:.3f}" if rk else "1.3 HDI",
            fig=fig, data=d, source="Source: UNDP Human Development Report 2026, composite indices time series.",
            footnote="Ranks change between HDR editions because the whole series is revised; compare values from the "
                     "same edition only. HDR 2026 publishes rank 96 of 193; ties and countries with missing values can "
                     "make the computed rank differ.",
            takeaway=tk,
            metrics=[("HDI", f"{rk['value']:.3f} ({rk['year']})" if rk else "n/a"),
                     ("Global rank (computed)", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a"),
                     ("ASEAN rank", rank.asean(rk))]))
    # components vs region
    comps = []
    for lab, code in [("Life expectancy at birth, years", "SP.DYN.LE00.IN"),
                      ("Adult literacy rate, %", "SE.ADT.LITR.ZS"),
                      ("Secondary gross enrolment, %", "SE.SEC.ENRR"),
                      ("Tertiary gross enrolment, %", "SE.TER.ENRR")]:
        x = apis.wdi(code)
        v, y = last(x, FOCUS)
        r, ry = last(x, REGION)
        if v is not None:
            comps.append((lab, v, y, r, ry, f"WDI {code}"))
    if h is not None:
        for lab, var in [("Expected years of schooling", "eys"), ("Mean years of schooling", "mys")]:
            x = _hdr_long(h, var)
            eap = h[h.country.str.contains("East Asia and the Pacific", case=False, na=False)].iso3.tolist()
            v, y = last(x, FOCUS)
            r, ry = last(x, eap[0]) if eap else (None, None)
            if v is not None:
                comps.append((lab, v, y, r, ry, "UNDP HDR"))
    if comps:
        from plotly.subplots import make_subplots
        fig = make_subplots(rows=1, cols=len(comps), subplot_titles=[c[0] for c in comps])
        for i, c in enumerate(comps, 1):
            fig.add_trace(go.Bar(x=[f"Vietnam ({c[2]})", f"EAP ({c[4]})"], y=[c[1], c[3]],
                                 marker_color=["#C8102E", "#444444"], showlegend=False,
                                 text=[f"{c[1]:.1f}", f"{c[3]:.1f}" if c[3] else "n/a"], textposition="outside"),
                          row=1, col=i)
        fig.update_layout(height=380)
        fig.update_annotations(font_size=11)
        t = pd.DataFrame(comps, columns=["Indicator", "Vietnam", "VN year", "East Asia & Pacific", "EAP year", "Source"])
        blocks.append(Block(title="Vietnam vs the East Asia & Pacific average", fig=fig, data=t,
                            source="Source: World Bank WDI (SP.DYN.LE00.IN, SE.ADT.LITR.ZS, SE.SEC.ENRR, SE.TER.ENRR) "
                                   "and UNDP HDR 2026; EAP = World Bank EAS aggregate / UNDP East Asia and the Pacific.",
                            footnote="Each bar shows its latest year; literacy is available only for a few years.",
                            takeaway=_vs_region_takeaway(comps)))
    return blocks
