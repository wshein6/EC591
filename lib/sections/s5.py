"""Section 5 · Position in global value chains (Anjali's spec). Data: OECD TiVA 2025 edition."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from .. import files, rank
from ..common import END_USE
from ..config import ASEAN, FOCUS, color, name
from ..ui import Block, hbar, line, missing

SRC = ("Source: OECD Trade in Value Added (TiVA) 2025 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, "
       "FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.")
NEED = ("Needs the OECD TiVA 2025 extract (data/processed/tiva.csv). Run `python pipeline/fetch_tiva.py` where the "
        "internet is available, or download from data-explorer.oecd.org (not stats.oecd.org, offline since July 2024) "
        "and save with columns `iso3, year, measure, industry, value`.")
TOTAL = {"_T", "DTOTAL", "TOTAL"}


def _tiva():
    d = files.csv("tiva.csv")
    if d is None:
        return None
    d["industry"] = d["industry"].astype(str)
    return d


def _m(d, measure, total=True):
    x = d[d.measure == measure]
    if total:
        x = x[x.industry.isin(TOTAL)]
    return x[["iso3", "year", "industry", "value"] + (["industry_label"] if "industry_label" in x else [])]


def _ecos(d):
    return set(d.iso3[d.iso3.str.len() == 3]) - {"WLD", "W", "EU27", "OECD", "ASEAN", "EA20", "APEC", "G20", "ROW"}


# ------------------------------------------------------------------ 5.1
def foreign_content(peers: list[str]) -> list[Block]:
    d = _tiva()
    if d is None:
        return [missing("5.1 Value-added vs gross exports", NEED)]
    dva, fva = _m(d, "EXGR_DVA"), _m(d, "EXGR_FVA")
    v_d = dva[dva.iso3 == FOCUS].sort_values("year")
    v_f = fva[fva.iso3 == FOCUS].sort_values("year")
    v_d = v_d[v_d.year >= 2005]; v_f = v_f[v_f.year >= 2005]
    fig = go.Figure([
        go.Scatter(x=v_d.year, y=v_d.value / 1e3, name="Domestic value added", stackgroup="a",
                   line=dict(color="#C8102E")),
        go.Scatter(x=v_f.year, y=v_f.value / 1e3, name="Foreign value added", stackgroup="a",
                   line=dict(color="#1F3A68")),
    ])
    fig.update_layout(xaxis_title="Year", yaxis_title="Gross exports, current US$ billions")
    sh = _m(d, "EXGR_FVASH")
    ly = int(sh[sh.iso3 == FOCUS].year.max())
    isos = [FOCUS, *peers, "CHN", "WLD"]
    b = sh[(sh.year == ly) & sh.iso3.isin(isos)].copy()
    b["economy"] = b.iso3.map(name)
    fig2 = hbar(b, "value", "economy", f"Foreign value added, % of gross exports ({ly})", highlight="Vietnam",
                text_fmt="{:.1f}%")
    ecos = _ecos(sh)
    rk = rank.ranks(sh[sh.iso3.isin(ecos)], None, FOCUS, year=ly)
    vf = sh[sh.iso3 == FOCUS].set_index("year").value
    # VAX table
    gx = _m(d, "EXGR")
    vax = gx.merge(dva, on=["iso3", "year", "industry"], suffixes=("_g", "_d"))
    vax["VAX ratio, %"] = vax.value_d / vax.value_g * 100
    yrs = [y for y in [2005, 2010, 2015, 2020, 2022, int(vax.year.max())] if y in set(vax.year)]
    yrs = sorted(set(yrs))
    vt = vax[vax.iso3.isin(["VNM", "CHN", "JPN", "USA", "WLD"]) & vax.year.isin(yrs)]
    vt = vt.pivot(index="iso3", columns="year", values="VAX ratio, %").round(1)
    vt.index = vt.index.map(name)
    blocks = [
        Block(title=f"5.1 Foreign content is {vf.get(ly, np.nan):.1f}% of Vietnam's gross exports ({ly})",
              fig=fig, data=pd.concat([v_d.assign(kind="DVA"), v_f.assign(kind="FVA")]), source=SRC,
              takeaway=(f"Foreign content rose from {vf.get(2015, np.nan):.1f}% in 2015 to {vf.get(ly, np.nan):.1f}% in "
                        f"{ly}: almost half of each export dollar is imported content." if 2015 in vf else ""),
              footnote="Use TiVA for every chart: other databases give different levels (the lecture's 2020 number "
                       "implies about 43%)."),
        Block(title="Foreign-content share: Vietnam vs peers, China and the world", fig=fig2, data=b, source=SRC,
              metrics=[("Rank among TiVA economies (highest foreign share = 1)",
                        f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a"),
                       ("ASEAN rank", rank.asean(rk))]),
        Block(title="Value-added share of exports (VAX ratio) — update of the lecture table", table=vt.reset_index(),
              source=SRC + " VAX = EXGR_DVA / EXGR.",
              footnote="Lecture slide (different database): Vietnam 62.6% in 2004 and 57.1% in 2020; world 79.2%."),
    ]
    return blocks


# ------------------------------------------------------------------ 5.2
def participation(peers: list[str]) -> list[Block]:
    d = _tiva()
    if d is None:
        return [missing("5.2 GVC participation", NEED)]
    bw, fw = _m(d, "EXGR_FVASH"), _m(d, "EXGR_DVAFXSH")
    p = bw.merge(fw, on=["iso3", "year"], suffixes=("_b", "_f"))
    p = p.rename(columns={"value_b": "backward", "value_f": "forward"})
    p["participation"] = p.backward + p.forward
    ly = int(p[p.iso3 == FOCUS].year.max())
    x = p[(p.year == ly) & p.iso3.isin([FOCUS, *peers, "CHN"])].sort_values("participation")
    x["economy"] = x.iso3.map(name)
    fig = go.Figure([
        go.Bar(y=x.economy, x=x.backward, orientation="h", name="Backward (foreign VA in own exports)",
               marker_color="#1F3A68"),
        go.Bar(y=x.economy, x=x.forward, orientation="h", name="Forward (own VA in partners' exports)",
               marker_color="#E0A100"),
    ])
    fig.update_layout(barmode="stack", xaxis_title=f"% of gross exports ({ly})")
    v = p[p.iso3 == FOCUS].sort_values("year")
    fig2 = go.Figure([
        go.Scatter(x=v.year, y=v.backward, name="Backward", line=dict(color="#1F3A68", width=3)),
        go.Scatter(x=v.year, y=v.forward, name="Forward", line=dict(color="#E0A100", width=3)),
        go.Scatter(x=v.year, y=v.participation, name="Participation (sum)", line=dict(color="#C8102E", dash="dash")),
    ])
    fig2.update_layout(xaxis_title="Year", yaxis_title="% of Vietnam's gross exports")
    a = v[v.year == 2015]
    z = v.iloc[-1]
    return [
        Block(title=f"5.2 Vietnam's GVC participation is {z.participation:.1f}% of exports, almost all backward ({ly})",
              fig=fig, data=x, source=SRC,
              footnote="Participation = backward + forward. High participation measures integration, not how much "
                       "value Vietnam keeps.",
              takeaway=(f"Participation rose from {a.participation.iloc[0]:.1f}% (2015) to {z.participation:.1f}% "
                        f"({int(z.year)}); backward {z.backward:.1f}%, forward {z.forward:.1f}%." if len(a) else "")),
        Block(title="Vietnam's backward and forward participation over time", fig=fig2, data=v, source=SRC),
    ]


# ------------------------------------------------------------------ 5.3
def position(peers: list[str]) -> list[Block]:
    d = _tiva()
    blocks = []
    if d is None:
        blocks.append(missing("5.3 Upstream or downstream?", NEED))
    else:
        p = _m(d, "EXGR_FVASH").merge(_m(d, "EXGR_DVAFXSH"), on=["iso3", "year"], suffixes=("_b", "_f"))
        ly = int(p[p.iso3 == FOCUS].year.max())
        p = p[(p.year == ly) & p.iso3.isin(_ecos(p))]
        p["position"] = np.log(1 + p.value_f / 100) - np.log(1 + p.value_b / 100)
        hi = [FOCUS, *peers, "CHN"]
        mx = max(p.value_b.max(), p.value_f.max()) * 1.05
        fig = go.Figure([
            go.Scatter(x=p[~p.iso3.isin(hi)].value_b, y=p[~p.iso3.isin(hi)].value_f, mode="markers",
                       marker=dict(color="#C9CED6", size=8), name="Other TiVA economies",
                       text=p[~p.iso3.isin(hi)].iso3, hovertemplate="%{text}<extra></extra>"),
            go.Scatter(x=[0, mx], y=[0, mx], mode="lines", name="45° line", line=dict(color="#999", dash="dash")),
        ])
        for i in hi:
            r = p[p.iso3 == i]
            if len(r):
                fig.add_trace(go.Scatter(x=r.value_b, y=r.value_f, mode="markers+text", text=[name(i)],
                                         textposition="top center", name=name(i),
                                         marker=dict(color=color(i), size=14 if i == FOCUS else 11)))
        fig.update_layout(xaxis_title=f"Backward participation, % of gross exports ({ly})",
                          yaxis_title=f"Forward participation, % of gross exports ({ly})", height=540)
        vn = p[p.iso3 == FOCUS]
        rk = rank.ranks(p.rename(columns={"position": "value"})[["iso3", "year", "value"]], None, FOCUS)
        blocks.append(Block(
            title=f"5.3 Vietnam is {'downstream' if vn.position.iloc[0] < 0 else 'upstream'}: "
                  f"position index {vn.position.iloc[0]:.2f}", fig=fig,
            data=p.rename(columns={"value_b": "backward", "value_f": "forward"}), source=SRC,
            footnote="Below the 45° line = downstream (more foreign inputs than own inputs sold to others). "
                     "Position index = ln(1 + forward) − ln(1 + backward); negative means downstream.",
            takeaway=(f"Vietnam is the {rk['global_n'] - rk['global_rank'] + 1}th most downstream of {rk['global_n']} "
                      f"TiVA economies." if rk else "")))
    ps = files.csv("product_shares_vnm.csv")
    if ps is not None:
        e = ps[ps.product_code.isin(END_USE)]
        yy = int(e.year.max())
        e = e[e.year == yy].copy()
        e["share_pct"] = e.value_usd / e.groupby("flow").value_usd.transform("sum") * 100
        fig = go.Figure([go.Bar(x=g.product_name, y=g.share_pct, name=f.capitalize(),
                                marker_color="#C8102E" if f == "exports" else "#1F3A68")
                         for f, g in e.groupby("flow")])
        fig.update_layout(barmode="group", xaxis_title="End use (UNCTAD stage of processing)",
                          yaxis_title=f"Share of Vietnam's goods trade, % ({yy})")
        w = e.pivot(index="product_name", columns="flow", values="share_pct")
        blocks.append(Block(
            title="Vietnam imports intermediates and exports consumer and capital goods", fig=fig, data=e,
            source="Source: WITS (UN Comtrade-based), UNCTAD stage-of-processing groups, product_shares_vnm.csv.",
            footnote="Shares computed over the four end-use groups.",
            takeaway=(f"Intermediates are {w.loc['Intermediate goods', 'imports']:.0f}% of imports but "
                      f"{w.loc['Intermediate goods', 'exports']:.0f}% of exports; consumer + capital goods are "
                      f"{w.loc[['Consumer goods', 'Capital goods'], 'exports'].sum():.0f}% of exports."
                      if "Intermediate goods" in w.index else "")))
    return blocks


# ------------------------------------------------------------------ 5.4
def sectors() -> list[Block]:
    d = _tiva()
    if d is None:
        return [missing("5.4 Which sectors are most integrated?", NEED)]
    s = d[(d.measure == "EXGR_FVASH") & (d.iso3 == FOCUS) & ~d.industry.isin(TOTAL)]
    ly = int(s.year.max())
    s = s[s.year == ly].copy()
    gx = d[(d.measure == "EXGR") & (d.iso3 == FOCUS) & (d.year == ly)].set_index("industry").value
    tot_gx = gx.get("_T", gx.sum())
    s = s[s.industry.map(gx).fillna(0) >= 0.01 * tot_gx]
    s["label"] = s.get("industry_label", s.industry)
    s = s.nlargest(15, "value")
    fig = hbar(s, "value", "label", f"Foreign value added, % of the industry's gross exports ({ly})",
               highlight=s.sort_values("value").label.iloc[-1], text_fmt="{:.0f}%")
    blocks = [Block(title=f"5.4 {s.label.iloc[0]} is Vietnam's most GVC-integrated industry ({ly})", fig=fig, data=s,
                    source=SRC, footnote="TiVA industries are broad (all electronics in one industry). Industries with "
                                         "less than 1% of Vietnam's gross exports are left out. Foreign-owned firms produce "
                                         "about 73% of exports (OECD Economic Survey of Viet Nam 2025).",
                    takeaway=", ".join(f"{r.label} {r.value:.0f}%" for r in s.head(3).itertuples()) + ".")]
    o = files.csv("tiva_fva_origin.csv")
    if o is None:
        blocks.append(missing("Where the foreign content comes from",
                              "Needs data/processed/tiva_fva_origin.csv (TiVA EXGR_FVA by source economy; columns "
                              "`origin, industry, year, value`). `pipeline/fetch_tiva.py` writes it when the OECD API "
                              "is reachable."))
        return blocks
    oy = int(o.year.max())
    o = o[o.year == oy]
    groups = {"CHN": "China", "KOR": "Korea", "JPN": "Japan", "TWN": "Chinese Taipei"}
    o = o.assign(grp=o.origin.map(groups).fillna(o.origin.map(lambda i: "ASEAN" if i in ASEAN else "Others")))
    rows = []
    for lab, sel in [("All industries", o.industry.isin(TOTAL)),
                     ("Electronics", o.industry.astype(str).str.contains("C26", na=False))]:
        x = o[sel].groupby("grp").value.sum()
        x = x / x.sum() * 100
        rows.extend({"scope": lab, "origin": k, "share": v} for k, v in x.items())
    t = pd.DataFrame(rows)
    pal = {"China": "#8C8C8C", "Korea": "#0F8B8D", "Japan": "#E0A100", "Chinese Taipei": "#7B5EA7",
           "ASEAN": "#1F3A68", "Others": "#D5D8DD"}
    fig2 = go.Figure([go.Bar(x=g.scope, y=g.share, name=k, marker_color=pal.get(k)) for k, g in t.groupby("origin")])
    fig2.update_layout(barmode="stack", yaxis_title=f"Share of Vietnam's foreign value added, % ({oy})",
                       xaxis_title="")
    top = t[t.scope == "All industries"].nlargest(2, "share")
    blocks.append(Block(title="Where the foreign content comes from", fig=fig2, data=t, source=SRC,
                        takeaway="Largest sources: " + ", ".join(f"{r.origin} ({r.share:.0f}%)" for r in top.itertuples())
                                 + "."))
    return blocks
