"""Section 3 · Openness & trade patterns (Naehal's spec)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from .. import apis, files, rank
from ..common import HS_SECTIONS, first_from, last, pick
from ..config import COLORS, FOCUS, REGION, WORLD, color, name
from ..ui import Block, hbar, line, missing

WITS = "WITS (UN Comtrade-based)"


# ------------------------------------------------------------------ 3.1
def openness(peers: list[str], start: int = 2000) -> list[Block]:
    df = apis.wdi("NE.TRD.GNFS.ZS")
    if df.empty:
        return [missing("3.1 Trade openness", "No openness data: the World Bank API failed and no saved copy exists.")]
    isos = [FOCUS, *peers, REGION, WORLD]
    d = pick(df, isos, start)
    v, y = last(df)
    v0, y0 = first_from(df, FOCUS, 2003)
    rk = rank.ranks(df, apis.economies() or None, FOCUS, higher_is_better=True, same_year=True)
    region_v = (df[(df.iso3 == REGION) & (df.year == y)].value.tolist() or [None])[0]

    fig = line(d, ytitle="Trade openness, % of GDP")
    fig.add_hline(y=100, line_dash="dot", line_color="#999",
                  annotation_text="Trade = 100% of GDP", annotation_position="bottom left")
    peer_latest = {p: (df[(df.iso3 == p) & (df.year == y)].value.tolist() or [None])[0] for p in peers}
    above = [name(p) for p, pv in peer_latest.items() if pv is not None and v > pv]
    take = (f"Vietnam's trade was {v:.0f}% of GDP in {y}"
            + (f", up from {v0:.0f}% in {y0}" if v0 is not None and v > v0 else
               f", compared with {v0:.0f}% in {y0}" if v0 is not None else "")
            + (f", higher than {', '.join(above)}" if above else "")
            + (f" and the East Asia & Pacific average ({region_v:.0f}%)" if region_v else "") + ".")
    metrics = [
        ("Vietnam openness", f"{v:.1f}% ({y})"),
        (f"Change since {y0}", f"{v - v0:+.1f} pp" if v0 is not None else "n/a"),
        ("Global rank", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a",
         f"Among economies with data in {rk['year']}" if rk else None),
        ("ASEAN rank", f"{rk['asean_rank']} of {rk['asean_n']}" if rk else "n/a"),
    ]
    blocks = [Block(
        title=(f"3.1 Vietnam trades {v:.0f}% of its GDP, ranking {rk['global_rank']} of {rk['global_n']} economies"
               if rk else f"3.1 Vietnam trades {v:.0f}% of its GDP"),
        fig=fig, data=d, metrics=metrics, takeaway=take,
        source=apis.stamp("NE.TRD.GNFS.ZS") + ". Ranking computed by the team.",
        footnote="Openness = (exports + imports of goods and services) / GDP. Ratios above 100% are common "
                 "for processing-trade economies because gross trade counts imported inputs twice. "
                 f"Ranks use all economies with data in {rk['year'] if rk else 'the latest year'}.",
    )]

    # add-on: size-adjusted openness
    pop = apis.wdi("SP.POP.TOTL")
    if not pop.empty:
        ecos = apis.economies() or set(df.iso3) - {REGION, WORLD, "EAS"}
        yy = y
        a = df[(df.year == yy) & df.iso3.isin(ecos)][["iso3", "country", "value"]]
        b = pop[(pop.year == yy) & pop.iso3.isin(ecos)][["iso3", "value"]].rename(columns={"value": "pop"})
        s = a.merge(b, on="iso3").dropna()
        s = s[(s.value > 0) & (s["pop"] > 0)]
        if len(s) >= 5:
            s["ln_pop"], s["ln_open"] = np.log(s["pop"]), np.log(s.value)
            slope, icpt = np.polyfit(s.ln_pop, s.ln_open, 1)
            xs = np.linspace(s.ln_pop.min(), s.ln_pop.max(), 50)
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=s.ln_pop, y=s.ln_open, mode="markers", text=s.country,
                                      marker=dict(color="#C9CED6", size=7), name="Other economies",
                                      hovertemplate="%{text}<extra></extra>"))
            fig2.add_trace(go.Scatter(x=xs, y=slope * xs + icpt, mode="lines", name="OLS fit",
                                      line=dict(color="#666", dash="dash")))
            for iso in [FOCUS, *peers]:
                r = s[s.iso3 == iso]
                if len(r):
                    fig2.add_trace(go.Scatter(x=r.ln_pop, y=r.ln_open, mode="markers+text", text=[name(iso)],
                                              textposition="top center", name=name(iso),
                                              marker=dict(color=color(iso), size=13 if iso == FOCUS else 10)))
            fig2.update_layout(xaxis_title="Log population (persons)",
                               yaxis_title="Log trade openness (% of GDP)")
            vn = s[s.iso3 == FOCUS]
            resid = float(vn.ln_open.iloc[0] - (slope * vn.ln_pop.iloc[0] + icpt)) if len(vn) else None
            blocks.append(Block(
                title="Add-on: Vietnam is far more open than its population size predicts",
                fig=fig2, data=s.drop(columns=[]), source=apis.stamp("NE.TRD.GNFS.ZS") + "; " +
                apis.stamp("SP.POP.TOTL").replace("Source: ", ""),
                footnote=f"{yy}, {len(s)} economies. Large countries trade less relative to GDP, so openness is "
                         "compared with the fitted line.",
                takeaway=(f"Vietnam sits {np.exp(resid):.1f}× above the openness predicted for its population."
                          if resid is not None else ""),
            ))
    return blocks


# ------------------------------------------------------------------ 3.2
def balance(start: int = 2000, unit: str = "US$ bn") -> list[Block]:
    codes = {"gx": "BX.GSR.MRCH.CD", "gm": "BM.GSR.MRCH.CD", "sx": "BX.GSR.NFSV.CD",
             "sm": "BM.GSR.NFSV.CD", "gdp": "NY.GDP.MKTP.CD"}
    s = {}
    for k, c in codes.items():
        d = apis.wdi(c)
        s[k] = d[d.iso3 == FOCUS].set_index("year")["value"]
    t = pd.DataFrame(s).dropna(subset=["gx", "gm"]).sort_index()
    t = t[t.index >= start]
    if t.empty:
        return [missing("3.2 Trade balance", "No balance-of-payments data for Vietnam.")]
    t["goods"] = t.gx - t.gm
    t["services"] = t.sx - t.sm
    if unit == "% of GDP":
        g, sv = t.goods / t.gdp * 100, t.services / t.gdp * 100
        ytitle = "Balance, % of GDP"
    else:
        g, sv = t.goods / 1e9, t.services / 1e9
        ytitle = "Balance, current US$ billions"
    fig = go.Figure([
        go.Bar(x=t.index, y=g, name="Goods balance", marker_color="#C8102E"),
        go.Bar(x=t.index, y=sv, name="Services balance", marker_color="#1F3A68"),
    ])
    fig.update_layout(barmode="group", xaxis_title="Year", yaxis_title=ytitle)
    fig.add_hline(y=0, line_color="#333", line_width=1)
    ly = int(t.goods.dropna().index.max())
    surplus_years = int((t.goods > 0).loc[ly - 9:ly].sum())
    sv_last = t.services.dropna()
    take = (f"Vietnam ran a goods {'surplus' if t.goods[ly] > 0 else 'deficit'} of US${abs(t.goods[ly]) / 1e9:.1f} bn "
            f"in {ly} (surplus in {surplus_years} of the last 10 years)")
    if len(sv_last):
        sy = int(sv_last.index.max())
        take += (f" and a services {'deficit' if sv_last[sy] < 0 else 'surplus'} of "
                 f"US${abs(sv_last[sy]) / 1e9:.1f} bn in {sy}.")
    out = t.reset_index().rename(columns={"index": "year"})
    blocks = [Block(
        title=(f"3.2 Goods {'surplus' if t.goods[ly] > 0 else 'deficit'} of US${abs(t.goods[ly]) / 1e9:.0f} bn in {ly}; "
               f"services {'deficit' if len(sv_last) and sv_last.iloc[-1] < 0 else 'surplus'}"),
        fig=fig, data=out, takeaway=take,
        source="Source: World Bank WDI, BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, "
               "NY.GDP.MKTP.CD; " + apis.stamp("BX.GSR.MRCH.CD").split("; ", 1)[-1],
        footnote="Balance-of-payments basis (IMF BPM6), not customs data, so values differ from GSO/customs totals.",
    )]

    pt = files.csv("partner_trade_vnm.csv")
    if pt is not None:
        yy = int(pt.year.max())
        p = pt[pt.year == yy].fillna(0).copy()
        p["total"] = p.exports_usd + p.imports_usd
        p = p.nlargest(12, "total")
        p["balance_bn"] = (p.exports_usd - p.imports_usd) / 1e9
        cols = ["#C8102E" if v > 0 else "#1F3A68" for v in p.sort_values("balance_bn").balance_bn]
        top = p.sort_values("balance_bn")
        fig2 = hbar(p, "balance_bn", "partner_name", "Bilateral goods balance (exports − imports), US$ billions",
                    colors=cols)
        blocks.append(Block(
            title=f"Add-on: Biggest surplus with {top.partner_name.iloc[-1]}, biggest deficit with {top.partner_name.iloc[0]} ({yy})",
            fig=fig2, data=p[["year", "partner_iso3", "partner_name", "exports_usd", "imports_usd", "balance_bn"]],
            source=f"Source: {WITS}, partner_trade_vnm.csv (Vietnam-reported goods trade).",
            footnote="Top 12 partners by total goods trade. Red = Vietnam surplus, navy = deficit.",
            takeaway=(f"Largest surplus: {top.partner_name.iloc[-1]} (US${top.balance_bn.iloc[-1]:.1f} bn); "
                      f"largest deficit: {top.partner_name.iloc[0]} (US${abs(top.balance_bn.iloc[0]):.1f} bn)."),
        ))
    return blocks


# ------------------------------------------------------------------ 3.3
def _product_shares():
    p = files.csv("product_shares_vnm.csv")
    if p is None:
        return None
    p = p[p.product_code.isin(HS_SECTIONS)].copy()
    # Recompute shares over the 16 HS sections (the file's 'share' column sums over overlapping groups).
    p["share"] = p.value_usd / p.groupby(["year", "flow"]).value_usd.transform("sum")
    return p


def products(year: int | None = None, flow: str = "exports") -> list[Block]:
    p = _product_shares()
    if p is None:
        return [missing("3.3 Export and import structure", "Needs product_shares_vnm.csv in data/processed/.")]
    years = sorted(p.year.unique())
    year = year or years[-1]
    d = p[(p.year == year) & (p.flow == flow)].copy()
    d["share_pct"] = d.share * 100
    fig = hbar(d, "share_pct", "product_name", f"Share of Vietnam's {flow}, %", highlight="Mach and Elec",
               text_fmt="{:.1f}%")
    fig.update_traces(customdata=d.sort_values("share_pct").value_usd / 1e9,
                      hovertemplate="%{y}: %{x:.1f}% (US$%{customdata:,.1f} bn)<extra></extra>")
    top = d.nlargest(3, "share_pct")
    blocks = [Block(
        title=f"3.3 Machinery and electronics dominate Vietnam's {flow} ({year})",
        fig=fig, data=d[["year", "flow", "product_code", "product_name", "value_usd", "share_pct"]],
        source=f"Source: {WITS} product groups (HS sections), product_shares_vnm.csv.",
        footnote="Shares computed over the 16 HS-section groups. Same groups for exports and imports, so the "
                 "overlap in machinery/electronics reflects processing trade.",
        takeaway="Top three: " + "; ".join(f"{r.product_name} {r.share_pct:.0f}%" for r in top.itertuples()) + ".",
    )]
    base = years[0]
    if base != year:
        b = p[(p.flow == flow) & p.year.isin([base, year])].copy()
        b["share_pct"] = b.share * 100
        order = b[b.year == year].sort_values("share_pct").product_name
        fig2 = go.Figure([
            go.Bar(y=b[b.year == yy].set_index("product_name").loc[order].index,
                   x=b[b.year == yy].set_index("product_name").loc[order].share_pct,
                   orientation="h", name=str(yy), marker_color="#C8102E" if yy == year else "#B8BEC8")
            for yy in [base, year]
        ])
        fig2.update_layout(barmode="group", xaxis_title=f"Share of Vietnam's {flow}, %",
                           height=600)
        me = b[b.product_name == "Mach and Elec"].set_index("year").share_pct
        blocks.append(Block(
            title=f"Add-on: {flow.capitalize()} structure, {base} vs {year}", fig=fig2,
            data=b[["year", "product_name", "value_usd", "share_pct"]],
            source=f"Source: {WITS}, product_shares_vnm.csv.",
            takeaway=(f"Machinery & electronics went from {me.get(base, float('nan')):.0f}% to "
                      f"{me.get(year, float('nan')):.0f}% of {flow}." if len(me) == 2 else ""),
        ))
    return blocks


# ------------------------------------------------------------------ 3.4
def partners() -> list[Block]:
    blocks = []
    for flow, fname in [("exports", "top15_exports_2023.csv"), ("imports", "top15_imports_2023.csv")]:
        d = files.csv(fname)
        if d is None:
            blocks.append(missing(f"3.4 Top {flow} partners", f"Needs {fname}."))
            continue
        yy = int(d.year.iloc[0])
        d["share_pct"] = d.share_of_total * 100
        col = {"exports": "#C8102E", "imports": "#1F3A68"}[flow]
        fig = hbar(d, "share_pct", "partner_name", f"Share of Vietnam's total goods {flow}, %",
                   colors=[col] * len(d), text_fmt="{:.1f}%")
        fig.update_traces(customdata=d.sort_values("share_pct")[f"{flow}_usd"] / 1e9,
                          hovertemplate="%{y}: %{x:.1f}% (US$%{customdata:,.1f} bn)<extra></extra>")
        t = d.iloc[0]
        word = "export market" if flow == "exports" else "import source"
        blocks.append(Block(
            title=f"3.4 {t.partner_name} is Vietnam's largest {word} ({yy})", fig=fig,
            data=d, source=f"Source: {WITS} bilateral goods trade, {fname}.",
            footnote=f"{yy}; share of Vietnam's total goods {flow} to/from all partners.",
            takeaway=(f"{t.partner_name} takes {t.share_pct:.1f}% of Vietnam's {flow} (US${t[f'{flow}_usd'] / 1e9:.0f} bn); "
                      f"the top 3 together take {d.share_pct.head(3).sum():.0f}%."),
        ))
    pt = files.csv("partner_trade_vnm.csv")
    if pt is not None:
        tot = pt.groupby("year").exports_usd.sum()
        sel = ["USA", "CHN", "KOR", "JPN"]
        s = pt[pt.partner_iso3.isin(sel)].copy()
        s["value"] = s.exports_usd / s.year.map(tot) * 100
        s["iso3"] = s.partner_iso3
        pal = {"USA": "#1F3A68", "CHN": "#8C8C8C", "KOR": "#0F8B8D", "JPN": "#E0A100"}
        fig = go.Figure([go.Scatter(x=g.year, y=g.value, name=g.partner_name.iloc[0], mode="lines+markers",
                                    line=dict(color=pal[i], width=2.5))
                         for i, g in s.sort_values("year").groupby("iso3")])
        fig.update_layout(xaxis_title="Year", yaxis_title="Share of Vietnam's goods exports, %")
        us = s[s.iso3 == "USA"].set_index("year").value
        blocks.append(Block(
            title="Add-on: The US share of Vietnam's exports keeps rising",
            fig=fig, data=s[["year", "partner_iso3", "partner_name", "exports_usd", "value"]],
            source=f"Source: {WITS}, partner_trade_vnm.csv.",
            footnote="Years available in the file only; lines connect available years.",
            takeaway=f"US share: {us.iloc[0]:.0f}% in {us.index[0]} → {us.iloc[-1]:.0f}% in {us.index[-1]}." if len(us) else "",
        ))
    return blocks


# ------------------------------------------------------------------ 3.5
def concentration() -> list[Block]:
    pt = files.csv("partner_trade_vnm.csv")
    if pt is not None:
        rows = []
        for (yy), g in pt.groupby("year"):
            for flow in ["exports", "imports"]:
                v = g[["partner_name", f"{flow}_usd"]].dropna()
                v = v[v[f"{flow}_usd"] > 0]
                sh = (v[f"{flow}_usd"] / v[f"{flow}_usd"].sum()).sort_values(ascending=False)
                hhi = float((sh ** 2).sum())
                rows.append(dict(year=yy, flow=flow, hhi=hhi, top1_share=sh.iloc[0], top2_share=sh.iloc[:2].sum(),
                                 top1_partner=v.loc[sh.index[0], "partner_name"], n_effective=1 / hhi))
        c = pd.DataFrame(rows)
        src = f"Source: {WITS}, partner_trade_vnm.csv; HHI computed by the team."
    else:
        c = files.csv("concentration_vnm.csv")
        if c is None:
            return [missing("3.5 Geographic concentration", "Needs partner_trade_vnm.csv or concentration_vnm.csv.")]
        src = f"Source: {WITS}, concentration_vnm.csv."
    blocks = []
    for flow in ["exports", "imports"]:
        d = c[c.flow == flow].sort_values("year")
        fig = go.Figure([
            go.Scatter(x=d.year, y=d.top1_share * 100, name="Top-1 partner share, %", mode="lines+markers",
                       line=dict(color="#C8102E", width=3)),
            go.Scatter(x=d.year, y=d.top2_share * 100, name="Top-2 partners share, %", mode="lines+markers",
                       line=dict(color="#1F3A68", width=2)),
            go.Scatter(x=d.year, y=d.hhi * 10000, name="HHI (0–10,000, right axis)", mode="lines+markers",
                       line=dict(color="#E0A100", width=2, dash="dash"), yaxis="y2"),
        ])
        fig.update_layout(xaxis_title="Year", yaxis_title="Share of Vietnam's goods " + flow + ", %",
                          yaxis2=dict(title="HHI (Σ share² × 10,000)", overlaying="y", side="right", showgrid=False))
        a, b = d.iloc[0], d.iloc[-1]
        blocks.append(Block(
            title=f"3.5 {flow.capitalize()}: {b.top1_partner} alone takes {b.top1_share * 100:.0f}% ({int(b.year)})",
            fig=fig, data=d, source=src,
            metrics=[("Top partner", f"{b.top1_partner} ({int(b.year)})"),
                     ("Top-1 share", f"{b.top1_share * 100:.1f}%"),
                     ("HHI", f"{b.hhi * 10000:,.0f}"),
                     ("Effective no. of partners", f"{b.n_effective:.1f}", "1 / HHI")],
            footnote="HHI = Σ(partner share²), shown ×10,000; above 1,500 is 'moderately concentrated' by the US DOJ "
                     "convention. Effective number of partners = 1/HHI.",
            takeaway=(f"The {flow} HHI moved from {a.hhi * 10000:,.0f} in {int(a.year)} to {b.hhi * 10000:,.0f} in "
                      f"{int(b.year)}; the effective number of partners fell from {a.n_effective:.1f} to "
                      f"{b.n_effective:.1f}." if b.hhi > a.hhi else
                      f"The {flow} HHI moved from {a.hhi * 10000:,.0f} in {int(a.year)} to {b.hhi * 10000:,.0f} in "
                      f"{int(b.year)}; effective partners {a.n_effective:.1f} → {b.n_effective:.1f}."),
        ))
    return blocks


# ------------------------------------------------------------------ 3.6
def evolution(peers: list[str], start: int = 2003, overlay: bool = False) -> list[Block]:
    series = {
        "Manufactures, % of merchandise exports": "TX.VAL.MANF.ZS.UN",
        "Food, % of merchandise exports": "TX.VAL.FOOD.ZS.UN",
        "Fuels, % of merchandise exports": "TX.VAL.FUEL.ZS.UN",
        "High-tech, % of manufactured exports": "TX.VAL.TECH.MF.ZS",
    }
    pal = ["#C8102E", "#0F8B8D", "#E0A100", "#1F3A68", "#7B5EA7"]
    fig, rows, summ = go.Figure(), [], []
    for (lab, code), col in zip(series.items(), pal):
        d = apis.wdi(code)
        d = d[(d.iso3 == FOCUS) & (d.year >= start)].sort_values("year")
        if d.empty:
            continue
        fig.add_trace(go.Scatter(x=d.year, y=d.value, name=lab, mode="lines", line=dict(color=col, width=2.5)))
        rows.append(d.assign(series=lab, code=code))
        summ.append(f"{lab.split(',')[0].lower()} {d.value.iloc[0]:.0f}% → {d.value.iloc[-1]:.0f}% "
                    f"({int(d.year.iloc[0])}–{int(d.year.iloc[-1])})")
    # services share of exports (BoP)
    sx, gx = apis.wdi("BX.GSR.NFSV.CD"), apis.wdi("BX.GSR.MRCH.CD")
    m = sx[sx.iso3 == FOCUS][["year", "value"]].merge(gx[gx.iso3 == FOCUS][["year", "value"]], on="year",
                                                       suffixes=("_s", "_g"))
    m = m[m.year >= start].sort_values("year")
    if len(m):
        m["value"] = m.value_s / (m.value_s + m.value_g) * 100
        fig.add_trace(go.Scatter(x=m.year, y=m.value, name="Services, % of goods + services exports",
                                 mode="lines", line=dict(color=pal[4], width=2.5, dash="dot")))
        rows.append(m.assign(iso3=FOCUS, series="Services share of exports", code="BoP"))
        summ.append(f"services {m.value.iloc[0]:.0f}% → {m.value.iloc[-1]:.0f}%")
    if not rows:
        return [missing("3.6 Export composition", "No WDI export-composition data.")]
    fig.update_layout(xaxis_title="Year", yaxis_title="Share, %")
    mf = rows[0] if rows[0].code.iloc[0] == "TX.VAL.MANF.ZS.UN" else None
    title36 = (f"3.6 Manufactures went from {mf.value.iloc[0]:.0f}% to {mf.value.iloc[-1]:.0f}% of merchandise exports "
               f"({int(mf.year.iloc[0])}–{int(mf.year.iloc[-1])})" if mf is not None else "3.6 Export composition")
    blocks = [Block(
        title=title36,
        fig=fig, data=pd.concat(rows)[["iso3", "year", "series", "code", "value"]],
        source="Source: World Bank WDI, TX.VAL.MANF.ZS.UN, TX.VAL.FOOD.ZS.UN, TX.VAL.FUEL.ZS.UN, TX.VAL.TECH.MF.ZS, "
               "BX.GSR.NFSV.CD, BX.GSR.MRCH.CD; " + apis.stamp("TX.VAL.MANF.ZS.UN").split("; ", 1)[-1],
        footnote="'High-tech' is a product label (share of manufactured exports): it may reflect assembly of imported "
                 "components, not domestic technology content. Services share uses BoP values.",
        takeaway="Vietnam: " + "; ".join(summ) + ".",
    )]
    if overlay:
        d = apis.wdi("TX.VAL.MANF.ZS.UN")
        d = pick(d, [FOCUS, *peers], start)
        blocks.append(Block(
            title="Peers: manufactures share of merchandise exports", fig=line(d, ytitle="Manufactures, % of merchandise exports"),
            data=d, source=apis.stamp("TX.VAL.MANF.ZS.UN")))
    return blocks


# ------------------------------------------------------------------ 3.7
def gravity() -> list[Block]:
    g = files.csv("gravity_panel_vnm.csv")
    if g is None:
        return [missing("3.7 Gravity", "Needs gravity_panel_vnm.csv.")]
    yy = int(g.year.max())
    g = g[g.year == yy].copy()
    # Partner GDP: prefer live WDI (current US$) for the same year; fall back to the file's value.
    gdp = apis.wdi("NY.GDP.MKTP.CD")
    gdp = gdp[gdp.year == yy].set_index("iso3")["value"]
    g["gdp_used"] = g.partner_iso3.map(gdp)
    file_gdp = np.exp(g.ln_gdp)
    g["gdp_source"] = np.where(g.gdp_used.notna(), "WDI", np.where(file_gdp.notna(), "file", None))
    g["gdp_used"] = g.gdp_used.fillna(file_gdp)
    g["ln_gdp_used"] = np.log(g.gdp_used)
    figs = []
    for xcol, xtitle, lab in [("ln_gdp_used", f"Log partner GDP (current US$, {yy})", "GDP"),
                              ("ln_dist", "Log distance from Vietnam (km)", "distance")]:
        d = g.dropna(subset=[xcol, "ln_exports"])
        if len(d) < 4:
            figs.append((lab, None, d, None))
            continue
        b, a = np.polyfit(d[xcol], d.ln_exports, 1)
        xs = np.linspace(d[xcol].min(), d[xcol].max(), 50)
        major = d.nlargest(8, "exports_usd").partner_iso3.tolist() + ["USA"]
        fig = go.Figure([
            go.Scatter(x=d[xcol], y=d.ln_exports, mode="markers+text",
                       text=[r.partner_name if r.partner_iso3 in major else "" for r in d.itertuples()],
                       textposition="top center", marker=dict(size=9, color=["#C8102E" if i == "USA" else "#1F3A68"
                                                                            for i in d.partner_iso3]),
                       name="Partners", hovertext=d.partner_name, hovertemplate="%{hovertext}<extra></extra>"),
            go.Scatter(x=xs, y=a + b * xs, mode="lines", name=f"OLS slope = {b:.2f}",
                       line=dict(color="#666", dash="dash")),
        ])
        fig.update_layout(xaxis_title=xtitle, yaxis_title=f"Log Vietnam exports to partner (US$, {yy})")
        figs.append((lab, fig, d, b))
    out = []
    for lab, fig, d, b in figs:
        if fig is None:
            out.append(missing(f"3.7 Exports vs {lab}", f"Too few partners with {lab} data in gravity_panel_vnm.csv."))
            continue
        sign = "rise" if b > 0 else "fall"
        extra = ""
        if lab == "distance" and "USA" in set(d.partner_iso3):
            bb, aa = np.polyfit(d.ln_dist, d.ln_exports, 1)
            u = d[d.partner_iso3 == "USA"].iloc[0]
            extra = f" The US sits {np.exp(u.ln_exports - (aa + bb * u.ln_dist)):.0f}× above the distance line."
        out.append(Block(
            title=f"3.7 Exports {sign} with partner {lab} (slope {b:.2f})", fig=fig,
            data=d[["year", "partner_iso3", "partner_name", "exports_usd", "gdp_used", "gdp_source", "distance_km",
                    "ln_exports", "ln_gdp_used", "ln_dist"]],
            source=f"Source: {WITS} bilateral exports; partner GDP from World Bank WDI NY.GDP.MKTP.CD (file value "
                   "where WDI missing); distances from gravity_panel_vnm.csv (approximate, capital-to-capital).",
            footnote=f"Illustrative bivariate fit on {len(d)} partners, {yy} — not the Lab I PPML structural gravity.",
            takeaway=(f"A 1% larger partner GDP goes with {b:.2f}% higher Vietnamese exports." if lab == "GDP" else
                      f"A 1% longer distance goes with {abs(b):.2f}% {'lower' if b < 0 else 'higher'} exports.") + extra,
        ))
    return out
