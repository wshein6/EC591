"""Section 2 · Macro indicators, business climate, governance and institutions (Anjali's spec)."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from .. import apis, files, rank
from ..common import asean_avg, last, pick
from ..config import ASEAN, FOCUS, REGION, color, name
from ..ui import Block, hbar, line, missing

WGI = {
    "Voice & Accountability": "GOV_WGI_VA.SC", "Political Stability": "GOV_WGI_PV.SC",
    "Government Effectiveness": "GOV_WGI_GE.SC", "Regulatory Quality": "GOV_WGI_RQ.SC",
    "Rule of Law": "GOV_WGI_RL.SC", "Control of Corruption": "GOV_WGI_CC.SC",
}
LPI = {"Overall": "LP.LPI.OVRL.XQ", "Customs": "LP.LPI.CUST.XQ", "Infrastructure": "LP.LPI.INFR.XQ",
       "International shipments": "LP.LPI.ITRN.XQ", "Logistics competence": "LP.LPI.LOGS.XQ",
       "Tracking & tracing": "LP.LPI.TRAC.XQ", "Timeliness": "LP.LPI.TIME.XQ"}


DB_NOTE = ("Doing Business (legacy) was discontinued in 2021 and its series has been withdrawn from World Bank data, "
           "so this section uses B-READY 2025.")
LPI_EDITION = {2022: 2023}   # WDI stores the LPI 2023 edition under the year 2022


def lpi_wdi(code: str) -> pd.DataFrame:
    """LPI series from WDI with years relabelled to the edition (2022 -> 2023)."""
    d = apis.wdi(code, start=2007)
    return d.assign(year=d.year.replace(LPI_EDITION)) if len(d) else d


def _ecos():
    return apis.economies() or None


def wgi(code: str) -> pd.DataFrame:
    alt = code.replace(".SC", "_SC")
    return apis.wdi(code, start=1996, alt_codes=((code, "3"), (alt, None), (alt, "3")))


# ------------------------------------------------------------------ 2.1
def gdp(peers: list[str], basis: str = "Current US$", start: int = 2005) -> list[Block]:
    if basis == "PPP":
        codes = ("NY.GDP.MKTP.PP.CD", "NY.GDP.PCAP.PP.CD")
        units = ("GDP, current international $ (PPP), billions", "GDP per capita, current international $ (PPP)")
    else:
        codes = ("NY.GDP.MKTP.CD", "NY.GDP.PCAP.CD")
        units = ("GDP, current US$ billions", "GDP per capita, current US$")
    blocks = []
    ranks = {}
    for code, unit, scale in zip(codes, units, (1e9, 1)):
        df = apis.wdi(code)
        d = pick(df, [FOCUS, *peers], start).copy()
        d["value"] = d.value / scale
        rk = rank.ranks(df, _ecos(), FOCUS, same_year=True)
        ranks[code] = rk
        v, y = last(df)
        kind = "GDP" if "MKTP" in code else "GDP per capita"
        above = [name(p) for p in peers if (last(df, p)[0] or 0) > (v or 0)]
        blocks.append(Block(
            title=f"2.1 {kind}: {('US$' if basis != 'PPP' else 'PPP $')}{v / scale:,.0f}{' bn' if scale > 1 else ''} in {y}"
            if v else f"2.1 {kind}",
            fig=line(d, ytitle=unit), data=d, source=apis.stamp(code) + ". Ranks computed by the team.",
            metrics=[(kind, f"{v / scale:,.0f}{' bn' if scale > 1 else ''} ({y})" if v else "n/a"),
                     ("Global rank", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a"),
                     ("ASEAN rank", rank.asean(rk))],
            takeaway=(f"{kind} is still below {', '.join(above)}." if above and kind == "GDP per capita" else
                      f"Vietnam ranks {rk['global_rank']} of {rk['global_n']} economies on {kind} ({rk['year']})."
                      if rk else ""),
        ))
    # growth with IMF forecasts
    g = apis.wdi("NY.GDP.MKTP.KD.ZG")
    gv = g[(g.iso3 == FOCUS) & (g.year >= start)].sort_values("year")
    imf = apis.imf("NGDP_RPCH", [FOCUS])
    last_actual = int(gv.year.max()) if len(gv) else 0
    fc = imf[(imf.iso3 == FOCUS) & (imf.year > last_actual) & (imf.year <= last_actual + 6)].sort_values("year")
    fig = go.Figure([
        go.Bar(x=gv.year, y=gv.value, name="Actual (World Bank WDI)", marker_color="#C8102E",
               text=[f"{x:.1f}" for x in gv.value], textposition="outside"),
        go.Bar(x=fc.year, y=fc.value, name="IMF WEO estimate / forecast", marker=dict(
            color="rgba(200,16,46,0.15)", line=dict(color="#C8102E", width=2), pattern_shape="/"),
            text=[f"{x:.1f}" for x in fc.value], textposition="outside"),
    ])
    fig.update_layout(xaxis_title="Year", yaxis_title="Real GDP growth, % per year")
    nso = files.manual("nso_latest.csv").set_index("indicator")
    avg = gv.value.mean() if len(gv) else None
    ranked = gv.sort_values("value", ascending=False)
    tk = ""
    if len(gv):
        tk = (f"Average real growth {avg:.1f}% a year over {int(gv.year.min())}–{last_actual}"
              f"; {last_actual}: {gv.value.iloc[-1]:.1f}%.")
        if len(fc):
            tk += f" IMF projects {fc.value.iloc[0]:.1f}% for {int(fc.year.iloc[0])}."
    blocks.append(Block(
        title=f"Real GDP growth averaged {avg:.1f}% a year since {start}" if avg else "Real GDP growth",
        fig=fig, data=pd.concat([gv.assign(kind="actual"), fc.assign(kind="IMF forecast")]),
        source=apis.stamp("NY.GDP.MKTP.KD.ZG") + "; IMF World Economic Outlook, DataMapper NGDP_RPCH, "
               + apis.stamp("NGDP_RPCH", "IMF").split("; ", 1)[-1],
        footnote=(f"Hatched bars are IMF figures for years without WDI data. Latest official estimate from the "
                  f"National Statistics Office: {int(nso.loc['GDP', 'year'])} GDP about US${nso.loc['GDP', 'value']:.0f} bn, "
                  f"growth {nso.loc['Real GDP growth', 'value']}%, GDP per capita US${nso.loc['GDP per capita', 'value']:,.0f}."),
        takeaway=tk))
    return blocks


# ------------------------------------------------------------------ 2.2
def poverty(peers: list[str], line_: str = "$2.15") -> list[Block]:
    blocks = []
    if line_ == "$2.15":
        p = apis.pip([FOCUS, *peers], 2.15, 2017)
        if not p.empty and "reporting_level" in p:
            p = p[p.reporting_level == "national"]
        p = p.rename(columns={"headcount": "value"})
        if "value" in p and len(p):
            p["value"] = p.value * 100
        src = "Source: World Bank Poverty and Inequality Platform API (povline=2.15, ppp_version=2017)."
        ytitle = "Population below $2.15 a day (2017 PPP), %"
    else:
        p = pick(apis.wdi("SI.POV.DDAY"), [FOCUS, *peers])
        src = apis.stamp("SI.POV.DDAY")
        ytitle = "Population below $3.00 a day (2021 PPP), %"
    if p.empty or "value" not in p:
        blocks.append(missing("2.2 Poverty", "Poverty data unavailable (PIP API failed and no saved copy)."))
    else:
        p = p.groupby(["iso3", "year"], as_index=False).value.mean()
        fig = line(p, ytitle=ytitle, markers=True)
        vn = p[p.iso3 == FOCUS].sort_values("year")
        blocks.append(Block(
            title=f"2.2 Extreme poverty fell from {vn.value.iloc[0]:.0f}% ({int(vn.year.iloc[0])}) to "
                  f"{vn.value.iloc[-1]:.1f}% ({int(vn.year.iloc[-1])})" if len(vn) else "2.2 Poverty",
            fig=fig, data=p, source=src,
            footnote="Survey years only, no interpolation. In June 2025 the World Bank replaced the $2.15 line with "
                     "$3.00 a day (2021 PPP); $2.15 is shown because the guidelines ask for it (switch above). "
                     "Vietnamese surveys before and after 2010 are not fully comparable.",
            takeaway=(f"Share below {line_}/day: {vn.value.iloc[0]:.1f}% in {int(vn.year.iloc[0])} → "
                      f"{vn.value.iloc[-1]:.1f}% in {int(vn.year.iloc[-1])}." if len(vn) else "")))
    gi = pick(apis.wdi("SI.POV.GINI"), [FOCUS, *peers])
    if len(gi):
        v, y = last(gi)
        blocks.append(Block(title=f"Gini index: {v:.1f} in {y}" if v else "Gini index",
                            fig=line(gi, ytitle="Gini index (0 = equal, 100 = unequal)", markers=True),
                            data=gi, source=apis.stamp("SI.POV.GINI"),
                            footnote="Survey years only.",
                            takeaway=f"Vietnam's Gini is {v:.1f} ({y}): moderate inequality." if v else ""))
    return blocks


# ------------------------------------------------------------------ 2.3
def business(peers: list[str]) -> list[Block]:
    blocks = []
    b = files.csv("bready_2025.csv")
    if b is None:
        blocks.append(missing(
            "2.3 B-READY 2025 pillar scores",
            "Needs data/processed/bready_2025.csv. Download the B-READY 2025 'PILLAR-TOPIC-SCORES' workbook from "
            "worldbank.org/en/businessready into data/raw/ and run "
            "`python -m pipeline.convert_bready data/raw/01_B-READY-2025-PILLAR-TOPIC-SCORES.xlsx`."))
    else:
        pil = b[b.topic.isna() | (b.topic == "")]
        d = pil[pil.iso3.isin([FOCUS, *peers])]
        fig = go.Figure([go.Bar(x=g.pillar, y=g.score, name=name(i), marker_color=color(i))
                         for i, g in d.groupby("iso3")])
        fig.update_layout(barmode="group", xaxis_title="B-READY pillar", yaxis_title="Score (0–100)")
        rows = []
        for pl, g in pil.groupby("pillar"):
            gg = g.rename(columns={"score": "value"}).assign(year=2025)
            rk = rank.ranks(gg, None, FOCUS)
            if rk:
                rows.append({"Pillar": pl, "Vietnam score": round(rk["value"], 2),
                             "Rank": f"{rk['global_rank']} of {rk['global_n']}",
                             "ASEAN rank": rank.asean(rk)})
        topics = b[(b.iso3 == FOCUS) & (b.pillar == "Overall")].sort_values("score")
        tk = ""
        if len(topics):
            tk = ("Weakest topics: " + ", ".join(f"{r.topic} ({r.score:.1f})" for r in topics.head(2).itertuples())
                  + "; strongest: " + ", ".join(f"{r.topic} ({r.score:.1f})" for r in topics.tail(2).itertuples()) + ".")
        blocks.append(Block(title="2.3 B-READY 2025: Vietnam's pillar scores and ranks", fig=fig, table=pd.DataFrame(rows),
                            data=d, source="Source: World Bank Business Ready 2025 (101 economies), pillar and topic "
                                           "scores workbook; ranks computed by the team.",
                            footnote=((f"Not covered by B-READY 2025: {', '.join(name(p) for p in peers if p not in set(pil.iso3))}. "
                                       if any(p not in set(pil.iso3) for p in peers) else "")
                                      + DB_NOTE),
                            takeaway=tk))
        if len(topics):
            tr = []
            for t_, g in b[b.pillar == "Overall"].groupby("topic"):
                rk = rank.ranks(g.rename(columns={"score": "value"}).assign(year=2025), None, FOCUS)
                if rk:
                    tr.append({"topic": t_, "score": rk["value"], "rank": f"{rk['global_rank']} of {rk['global_n']}"})
            tr = pd.DataFrame(tr)
            fig2 = hbar(tr, "score", "topic", "B-READY 2025 topic score (0–100)",
                        colors=["#C8102E" if v < 50 else "#1F3A68" for v in tr.sort_values("score").score],
                        text_fmt="{:.1f}")
            fig2.update_traces(customdata=tr.sort_values("score")["rank"],
                               hovertemplate="%{y}: %{x:.1f} (rank %{customdata})<extra></extra>")
            lo = tr.nsmallest(2, "score")
            blocks.append(Block(
                title=f"Vietnam's weakest B-READY topics: {lo.topic.iloc[0]} and {lo.topic.iloc[1]}", fig=fig2,
                data=tr, source="Source: World Bank Business Ready 2025; topic ranks among 101 economies computed by the team.",
                footnote="Red bars score below 50.",
                takeaway=f"{lo.topic.iloc[0]} scores {lo.score.iloc[0]:.1f} (rank {lo['rank'].iloc[0]}) and "
                         f"{lo.topic.iloc[1]} {lo.score.iloc[1]:.1f} (rank {lo['rank'].iloc[1]})."))
    return blocks


# ------------------------------------------------------------------ 2.4
def governance(peer: str = "THA") -> list[Block]:
    rows, radar = [], {}
    for lab, code in WGI.items():
        df = wgi(code)
        if df.empty:
            continue
        rk = rank.ranks(df, _ecos(), FOCUS, same_year=True)
        if not rk:
            continue
        y = rk["year"]
        old = df[(df.iso3 == FOCUS) & (df.year == y - 10)].value
        pv = df[(df.iso3 == peer) & (df.year == y)].value
        av = df[(df.iso3.isin(ASEAN)) & (df.year == y)].value.mean()
        radar[lab] = (rk["value"], float(pv.iloc[0]) if len(pv) else None, av)
        rows.append({"Dimension": lab, "Score (0–100)": round(rk["value"], 1), "Year": y,
                     "Global rank": f"{rk['global_rank']} of {rk['global_n']}",
                     "ASEAN rank": rank.asean(rk),
                     "Change over 10 years": round(rk["value"] - float(old.iloc[0]), 1) if len(old) else None})
    if not rows:
        return [missing("2.4 Governance (WGI)", "WGI 2025 revision unavailable from the World Bank API.")]
    cats = list(radar)
    fig = go.Figure()
    for lab, idx, col, dash in [(f"ASEAN average", 2, "#555555", "dash"), (name(peer), 1, color(peer), "solid"),
                                ("Vietnam", 0, "#C8102E", "solid")]:
        vals = [radar[c][idx] for c in cats]
        fig.add_trace(go.Scatterpolar(r=vals + vals[:1], theta=cats + cats[:1], name=lab,
                                      line=dict(color=col, dash=dash, width=3 if idx == 0 else 2),
                                      fill="toself" if idx == 0 else None, opacity=0.85))
    fig.update_layout(polar=dict(radialaxis=dict(range=[0, 100], title="Score (0–100)")), height=520)
    t = pd.DataFrame(rows)
    hi, lo = t.loc[t["Score (0–100)"].idxmax()], t.loc[t["Score (0–100)"].idxmin()]
    return [Block(
        title=f"2.4 Governance: strongest on {hi.Dimension}, weakest on {lo.Dimension}",
        fig=fig, table=t, source="Source: World Bank Worldwide Governance Indicators, 2025 revision (scores 0–100), "
                                 "World Bank API GOV_WGI_*.SC; ranks computed by the team. "
                                 + apis.stamp("GOV_WGI_RL.SC").split("; ", 1)[-1],
        footnote="The 2025 revision changed the method and no longer publishes percentile ranks; the old WGI site "
                 "is retired, so only the new data are used. ASEAN average = simple mean of members with data.",
        takeaway=f"{hi.Dimension} scores {hi['Score (0–100)']} (rank {hi['Global rank']}); {lo.Dimension} scores "
                 f"{lo['Score (0–100)']} (rank {lo['Global rank']}).")]


# ------------------------------------------------------------------ 2.5
def cpi_data():
    return files.csv("cpi.csv")


def corruption(peers: list[str]) -> list[Block]:
    c = cpi_data()
    if c is None:
        return [missing("2.5 Corruption Perceptions Index",
                        "Needs Transparency International's CPI 2025 full results (Excel). Upload it to data/raw/ and run "
                        "`python pipeline/fetch_cpi.py data/raw/<file>.xlsx` to build data/processed/cpi.csv. "
                        "Source: transparency.org/en/cpi/2025.")]
    c = c[c.year >= 2012]
    d = c[c.iso3.isin([FOCUS, *peers])][["iso3", "year", "score"]].rename(columns={"score": "value"})
    if "region" in c:
        ap = c[c.region == "AP"].groupby("year", as_index=False).score.mean().rename(columns={"score": "value"})
        d = pd.concat([d, ap.assign(iso3="EAS")])
    fig = line(d, ytitle="CPI score (0 = highly corrupt, 100 = very clean)", markers=True)
    fig.update_traces(selector=dict(name=name("EAS")), name="Asia-Pacific average (TI)")
    ly = int(c.year.max())
    allc = c[c.year == ly].rename(columns={"score": "value"})
    rk = rank.ranks(allc, None, FOCUS, same_year=True)
    a = allc[allc.iso3.isin(ASEAN)]
    fig2 = hbar(a.assign(economy=a.iso3.map(name)), "value", "economy", f"CPI {ly} score (0–100)", highlight="Vietnam",
                text_fmt="{:.0f}")
    vn = d[d.iso3 == FOCUS].sort_values("year")
    return [
        Block(title=f"2.5 Vietnam's CPI score rose from {vn.value.iloc[0]:.0f} ({int(vn.year.iloc[0])}) to "
                    f"{vn.value.iloc[-1]:.0f} ({int(vn.year.iloc[-1])})", fig=fig, data=d,
              source="Source: Transparency International, Corruption Perceptions Index 2025 (full results incl. 2012–2025).",
              footnote="Scores before 2012 use a different scale, so the chart starts in 2012.",
              metrics=[("CPI score", f"{rk['value']:.0f} ({ly})" if rk else "n/a"),
                       ("Global rank (computed)", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a"),
                       ("ASEAN rank", rank.asean(rk))],
              takeaway=f"Vietnam ranks {rk['global_rank']} of {rk['global_n']} and {rank.asean(rk)} in ASEAN ({ly})." if rk else ""),
        Block(title=f"ASEAN members, CPI {ly}", fig=fig2, data=a,
              source="Source: Transparency International CPI 2025."),
    ]


# ------------------------------------------------------------------ 2.6
def logistics(peers: list[str]) -> list[Block]:
    blocks = []
    comp = {}
    for lab, code in LPI.items():
        comp[lab] = lpi_wdi(code)
    ov = comp["Overall"]
    if ov.empty:
        return [missing("2.6 LPI", "No LPI data from the World Bank API.")]
    ly = int(ov[ov.iso3 == FOCUS].year.max())
    rows = []
    for lab, df in comp.items():
        x = df[(df.year == ly) & df.iso3.isin([FOCUS, *peers])]
        rows.extend({"component": lab, "iso3": r.iso3, "value": r.value} for r in x.itertuples())
    t = pd.DataFrame(rows)
    fig = go.Figure([go.Bar(x=g.component, y=g.value, name=name(i), marker_color=color(i))
                     for i, g in t.groupby("iso3", sort=False)])
    fig.update_layout(barmode="group", xaxis_title="LPI component", yaxis_title=f"LPI score, 1 (low) to 5 (high), {ly}",
                      yaxis_range=[1, 5])
    rk = rank.ranks(ov, _ecos(), FOCUS, year=ly)
    vn = t[t.iso3 == FOCUS].set_index("component").value
    blocks.append(Block(
        title=f"2.6 LPI {ly}: Vietnam scores {vn.get('Overall', float('nan')):.1f}, rank {rk['global_rank']} of {rk['global_n']}"
        if rk else f"2.6 LPI {ly}", fig=fig, data=t,
        source="Source: World Bank WDI, LP.LPI.OVRL.XQ and components (CUST, INFR, ITRN, LOGS, TRAC, TIME); "
               + apis.stamp("LP.LPI.OVRL.XQ").split("; ", 1)[-1],
        metrics=[("LPI overall", f"{vn.get('Overall', float('nan')):.2f} ({ly})"),
                 ("Global rank (computed)", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
                  "Ties share the same rank"),
                 ("ASEAN rank", rank.asean(rk))],
        takeaway=(f"Best component: {vn.drop('Overall').idxmax()} ({vn.drop('Overall').max():.1f}); weakest: "
                  f"{vn.drop('Overall').idxmin()} ({vn.drop('Overall').min():.1f})." if len(vn) > 1 else "")))
    h = ov[ov.iso3.isin([FOCUS, *peers])]
    blocks.append(Block(title="LPI overall score by edition, 2007–2023", fig=line(h, ytitle="LPI score (1–5)", markers=True),
                        data=h, source=apis.stamp("LP.LPI.OVRL.XQ"),
                        footnote="LPI editions: 2007, 2010, 2012, 2014, 2016, 2018, 2023. WDI stores the 2023 edition "
                                 "under the year 2022; it is labelled 2023 here."))
    blocks += lpi2(peers)
    return blocks


def _lc(s: str) -> str:
    return s if len(s) > 1 and (s[1].isupper() or s[1].isdigit()) else s[0].lower() + s[1:]


def lpi2(peers: list[str]) -> list[Block]:
    """LPI 2.0 (World Bank, 2026). No overall score exists: rank Vietnam on each core indicator."""
    l2 = files.csv("lpi2.csv")
    if l2 is None:
        return [missing("LPI 2.0 (2026, new method)",
                        "Needs the LPI 2.0 indicators (World Bank Data360, dataset WB_LPI_20). Upload the CSV to "
                        "data/raw/ and run `python -m pipeline.convert_lpi2 <file>` to write data/processed/lpi2.csv.")]
    ecos = _ecos()
    rows, pct = [], []
    show = [FOCUS, *[p for p in peers if p != FOCUS]]
    for code, g in l2.groupby("indicator", sort=False):
        hib = bool(g.higher_is_better.iloc[0])
        rk = rank.ranks(g, ecos, FOCUS, higher_is_better=hib, same_year=True)
        if not rk:
            continue
        y = rk["year"]
        gy = g[g.year == y].set_index("iso3").value
        row = {"Indicator": g.label.iloc[0], "Unit": g.unit.iloc[0], "Year": y}
        for iso in show:
            row[name(iso)] = gy.get(iso, float("nan"))
        row["Vietnam: global rank"] = f"{rk['global_rank']} of {rk['global_n']}"
        row["Vietnam: ASEAN rank"] = rank.asean(rk)
        rows.append(row)
        pct.append({"economy": g.label.iloc[0],
                    "value": 100 * (rk["global_n"] - rk["global_rank"]) / max(rk["global_n"] - 1, 1)})
    if not rows:
        return [missing("LPI 2.0 (2026, new method)", "Vietnam has no values in lpi2.csv.")]
    t = pd.DataFrame(rows)
    p = pd.DataFrame(pct).sort_values("value")
    best, worst = p.iloc[-1], p.iloc[0]
    yr = int(t.Year.max())
    return [Block(
        title=f"LPI 2.0 ({yr} data): Vietnam is strongest on {_lc(best.economy)}, weakest on {_lc(worst.economy)}",
        fig=hbar(p, "value", "economy", "Percentile among economies with data (100 = best)", text_fmt="{:.0f}"),
        table=t, data=l2[l2.iso3.isin(show)],
        source="Source: World Bank Logistics Performance Indicators (LPI) 2.0, Data360 dataset WB_LPI_20; lpi2.csv.",
        takeaway=f"Vietnam ranks {t.set_index('Indicator').loc[best.economy, 'Vietnam: global rank']} on "
                 f"{_lc(best.economy)} but {t.set_index('Indicator').loc[worst.economy, 'Vietnam: global rank']} "
                 f"on {_lc(worst.economy)}.",
        footnote="LPI 2.0 uses measured data (shipping schedules, port and airport dwell times, postal tracking) and "
                 "has no overall score or overall ranking, so the doc's 'LPI 2.0 rank' is shown per core indicator. "
                 "Time measures are medians; for those, lower is better. Kept separate from the 1–5 LPI scores "
                 "because the method differs.")]


# ------------------------------------------------------------------ 2.7
def scorecard() -> list[Block]:
    imp = files.manual("scorecard_implications.csv").set_index("index")["implication"]
    pub = files.manual("published_ranks.csv").set_index("index")
    rows = []
    no_data = {}

    def add(label, rk, pubkey=None):
        p = pub.loc[pubkey] if pubkey in pub.index else None
        if rk and rk.get("asean_missing"):
            no_data[label.split(":")[0]] = rk["asean_missing"]
        rows.append({
            "Index": label + (f" ({rk['year']})" if rk else ""),
            "Value": round(rk["value"], 3) if rk else None,
            "Global rank (computed)": f"{rk['global_rank']} / {rk['global_n']}" if rk else "n/a",
            "Published rank": f"{int(p.published_rank)} / {int(p.published_n)}" if p is not None else "",
            "ASEAN rank": rank.asean(rk).split(" (")[0],
            "Implication for trade and investment": imp.get(label, ""),
        })

    from .s1 import _hdr, _hdr_long
    h = _hdr()
    add("HDI", rank.ranks(_hdr_long(h, "hdi")[lambda x: x.iso3.str.len() == 3], None, FOCUS, same_year=True)
        if h is not None else None, "HDI")
    b = files.csv("bready_2025.csv")
    if b is not None:
        oe = b[(b.pillar.str.contains("Operational", case=False)) & (b.topic.isna() | (b.topic == ""))]
        add("B-READY: operational efficiency", rank.ranks(oe.rename(columns={"score": "value"}).assign(year=2025),
                                                          None, FOCUS), "B-READY operational efficiency")
    else:
        add("B-READY: operational efficiency", None, "B-READY operational efficiency")
    for lab in ["Rule of Law", "Political Stability"]:
        add(f"WGI: {lab}", rank.ranks(wgi(WGI[lab]), _ecos(), FOCUS, same_year=True))
    c = cpi_data()
    add("CPI", rank.ranks(c[c.year == c.year.max()].rename(columns={"score": "value"}), None, FOCUS)
        if c is not None else None, "CPI")
    ov = lpi_wdi("LP.LPI.OVRL.XQ")
    add("LPI", rank.ranks(ov, _ecos(), FOCUS, same_year=True) if len(ov) else None, "LPI")
    t = pd.DataFrame(rows)
    return [Block(
        title="2.7 Scorecard: Vietnam's rankings and what they mean for trade and FDI", table=t,
        source="Ranks computed by the team from each source's latest data (global = economies with data; ASEAN = out of all "
               "11 members, with members lacking data named). Published ranks: UNDP HDR 2026, B-READY 2025, TI CPI 2025, LPI 2023.",
        footnote=(("ASEAN ranks are out of 11 and exclude members with no data: "
                   + "; ".join(f"{k} – {', '.join(v)}" for k, v in no_data.items()) + ". ") if no_data else "")
                 + "Where computed and published ranks differ, the Data checks page lists the difference "
                   "(usually ties or economies missing from one release).",
        takeaway="Vietnam's institutions rank lower than its human capital and logistics: stability and fast "
                 "administration attract export FDI, while legal protection and corruption remain the weak points."
        if len(t) else "")]
