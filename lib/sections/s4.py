"""Section 4 · Trade specialization & comparative advantage (Naehal's spec)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from .. import apis, files, rank
from ..common import HS_SECTIONS, pick
from ..config import ASEAN, FOCUS, color, name
from ..ui import Block, hbar, line, missing

WITS_RCA = "WITS (UN Comtrade-based) revealed comparative advantage, rca_sectors_heatmap.csv"
RCA_NOTE = ("Balassa RCA = (sector's share of the country's exports) / (sector's share of world exports). "
            "RCA > 1 means the country's export share in that sector exceeds the world's.")


def _rca():
    d = files.csv("rca_sectors_heatmap.csv")
    if d is None:
        d = files.csv("rca_wits.csv")
    if d is None:
        return None
    return d[d.product_code.isin(HS_SECTIONS)]


def years() -> list[int]:
    d = _rca()
    return sorted(d.year.unique().tolist()) if d is not None else []


# ------------------------------------------------------------------ 4.1
def rca_peers(peers: list[str], year: int | None = None) -> list[Block]:
    d = _rca()
    if d is None:
        return [missing("4.1 RCA", "Needs rca_sectors_heatmap.csv.")]
    year = year or int(d.year.max())
    isos = [FOCUS, *[p for p in peers if p in set(d.iso3)]]
    h = d[(d.year == year) & d.iso3.isin(isos)]
    order = h[h.iso3 == FOCUS].sort_values("rca", ascending=False).product_name.tolist()
    z = h.pivot(index="product_name", columns="iso3", values="rca").reindex(index=order, columns=isos)
    zc = np.log10(z.clip(lower=0.01))  # colour on log scale so RCA=1 is the midpoint
    fig = go.Figure(go.Heatmap(
        z=zc.values, x=[name(i) for i in z.columns], y=z.index, text=z.round(2).values, texttemplate="%{text}",
        colorscale=[[0, "#1F3A68"], [0.5, "#F7F7F7"], [1, "#C8102E"]], zmid=0, zmin=-1.5, zmax=1.5,
        colorbar=dict(title="RCA", tickvals=[-1, 0, 1], ticktext=["0.1", "1", "10"]),
        hovertemplate="%{y} · %{x}: RCA %{text}<extra></extra>",
    ))
    fig.update_layout(height=620, xaxis_title="Economy", yaxis_title="Sector (HS section group)",
                      yaxis=dict(autorange="reversed"))
    vn = h[h.iso3 == FOCUS].copy()
    strong = vn[vn.rca > 1].sort_values("rca", ascending=False)
    fig2 = hbar(vn, "rca", "product_name", f"Revealed comparative advantage (Balassa), {year}",
                colors=["#C8102E" if r > 1 else "#B8BEC8" for r in vn.sort_values("rca").rca], text_fmt="{:.2f}")
    fig2.add_vline(x=1, line_dash="dash", line_color="#333", annotation_text="RCA = 1")
    fig2.update_xaxes(type="log")
    peer_notes = []
    for p in isos[1:]:
        pp = h[h.iso3 == p].nlargest(2, "rca")
        if len(pp):
            peer_notes.append(f"{name(p)}: " + ", ".join(f"{r.product_name} ({r.rca:.1f})" for r in pp.itertuples()))
    return [
        Block(title=f"4.1 Vietnam's strongest RCAs are in {', '.join(strong.product_name.head(3))} ({year})",
              fig=fig, data=h[["iso3", "country", "year", "product_code", "product_name", "rca"]],
              source=f"Source: {WITS_RCA}.", footnote=RCA_NOTE + " Colour on a log scale centred at RCA = 1.",
              takeaway="Top sectors by peer — " + "; ".join(peer_notes) + "."),
        Block(title=f"Vietnam has RCA > 1 in {len(strong)} of {len(vn)} sectors ({year})", fig=fig2,
              data=vn[["year", "product_name", "rca"]], source=f"Source: {WITS_RCA}.", footnote=RCA_NOTE + " Log axis.",
              takeaway=f"Footwear RCA is {vn.set_index('product_name').rca.get('Footwear', float('nan')):.1f}; "
                       f"machinery & electronics {vn.set_index('product_name').rca.get('Mach and Elec', float('nan')):.2f}."),
    ]


# ------------------------------------------------------------------ 4.2
def _manuf_note(d, a: str, b: str) -> str:
    """Brief: say machinery/electronics RCA rose, so the narrowing is not a loss of manufacturing strength."""
    m = d[d.product_name.str.contains("Mach", case=False)]
    if m.empty:
        return ""
    r = m.iloc[0]
    lost = d[(d[a] > 1) & (d[b] <= 1)].product_name.tolist()
    word = "rose" if r[b] > r[a] else "fell"
    s = f" Machinery and electronics RCA {word} from {r[a]:.2f} to {r[b]:.2f}"
    if lost:
        s += f", while the {' and '.join(lost)} group{'s' if len(lost) > 1 else ''} dropped below 1"
    s += (", so the narrowing reflects a move out of farm and resource goods, not lost manufacturing strength."
          if r[b] > r[a] else ".")
    return s


def rca_shift() -> list[Block]:
    d = files.csv("rca_dynamics_vnm_2013_2022.csv")
    y0, y1 = 2013, 2022
    src = "Source: WITS RCA, rca_dynamics_vnm_2013_2022.csv."
    if d is None:
        r = _rca()
        if r is None:
            return [missing("4.2 RCA shift", "Needs rca_dynamics_vnm_2013_2022.csv or rca_sectors_heatmap.csv.")]
        v = r[r.iso3 == FOCUS]
        y0, y1 = 2013 if 2013 in set(v.year) else int(v.year.min()), int(v.year.max())
        d = v[v.year == y0][["product_name", "rca"]].merge(v[v.year == y1][["product_name", "rca"]],
                                                           on="product_name", suffixes=(f"_{y0}", f"_{y1}"))
        d["delta"] = d[f"rca_{y1}"] - d[f"rca_{y0}"]
        d["direction"] = np.where(d.delta > 0.1, "gained", np.where(d.delta < -0.1, "lost", "stable"))
        src = f"Source: {WITS_RCA}; change computed by the team."
    a, b = f"rca_{y0}", f"rca_{y1}"
    pal = {"gained": "#0F8B8D", "lost": "#C8102E", "stable": "#8C8C8C"}
    mx = max(d[a].max(), d[b].max()) * 1.3
    fig = go.Figure([go.Scatter(x=[0.03, mx], y=[0.03, mx], mode="lines", name="45° line (no change)",
                                line=dict(color="#999", dash="dash"))])
    for k, g in d.groupby("direction"):
        fig.add_trace(go.Scatter(x=g[a], y=g[b], mode="markers+text", text=g.product_name, name=k.capitalize(),
                                 textposition="top center", marker=dict(size=11, color=pal.get(k, "#555"))))
    fig.add_hline(y=1, line_color="#ccc"); fig.add_vline(x=1, line_color="#ccc")
    fig.update_xaxes(type="log", title=f"RCA {y0} (log scale)")
    fig.update_yaxes(type="log", title=f"RCA {y1} (log scale)")
    fig.update_layout(height=560)
    t = d.sort_values("delta", ascending=False)[["product_name", a, b, "delta", "direction"]]
    g = t[t.direction == "gained"].product_name.tolist()
    l_ = t[t.direction == "lost"].sort_values("delta").product_name.tolist()
    n0, n1 = int((d[a] > 1).sum()), int((d[b] > 1).sum())
    still = d[(d[b] > 1) & (d.delta < 0)].product_name.tolist()
    return [
        Block(title=f"4.2 Comparative advantage shifted toward {', '.join(g[:3]) or 'no sector'} ({y0}→{y1})",
              fig=fig, data=d, source=src,
              footnote="Above the 45° line = RCA rose. Gained/lost = change larger than ±0.1 (team threshold).",
              takeaway=(f"Gained: {', '.join(g) or 'none'}. Lost most: {', '.join(l_[:4])}. "
                        + (f"{', '.join(still)} still have RCA > 1 despite falling." if still else ""))),
        Block(title="Sectors sorted by RCA change", table=t.round(2), source=src,
              metrics=[(f"Sectors with RCA > 1, {y0}", str(n0)), (f"Sectors with RCA > 1, {y1}", str(n1))],
              takeaway=f"Vietnam had RCA > 1 in {n0} sectors in {y0} and {n1} in {y1}: specialization narrowed."
              + _manuf_note(d, a, b) if n1 < n0 else f"Vietnam had RCA > 1 in {n0} sectors in {y0} and {n1} in {y1}."
              + _manuf_note(d, a, b)),
    ]


# ------------------------------------------------------------------ 4.3
def endowments(peers: list[str]) -> list[Block]:
    blocks = []
    pwt = files.csv("endowments_pwt.csv")
    if pwt is not None:
        d = pwt.rename(columns={"countrycode": "iso3"})
        d = d[d.iso3.isin([FOCUS, *peers])].assign(value=lambda x: x.k_per_worker_rel_us * 100)
        v = d[d.iso3 == FOCUS].dropna(subset=["value"]).sort_values("year")
        fig = line(d, ytitle="Capital per worker, % of US level")
        lowest = d[d.year == v.year.iloc[-1]].nsmallest(1, "value").iso3.iloc[0]
        blocks.append(Block(
            title=f"4.3 Vietnam has {v.value.iloc[-1]:.0f}% of US capital per worker ({int(v.year.iloc[-1])})",
            fig=fig, data=d[["iso3", "country", "year", "rnna", "emp", "k_per_worker", "value"]],
            source="Source: Penn World Table (rnna / emp), endowments_pwt.csv; ratio to US computed by the team.",
            footnote="Capital stock at constant 2017 national prices (rnna) divided by persons engaged (emp).",
            takeaway=f"Vietnam's K/L ratio is {v.value.iloc[-1]:.0f}% of the US level"
                     + (" — the lowest of the group: labor-abundant." if lowest == FOCUS else "."),
        ))
    else:
        blocks.append(missing("4.3 Capital per worker", "Needs endowments_pwt.csv (Penn World Table)."))

    rents = apis.wdi("NY.GDP.TOTL.RT.ZS")
    if not rents.empty:
        d = pick(rents, [FOCUS, *peers], 2000)
        v = d[d.iso3 == FOCUS].sort_values("year")
        rk = rank.ranks(rents[rents.iso3.isin(ASEAN)], None, FOCUS, higher_is_better=True)
        mx = v.loc[v.value.idxmax()]
        blocks.append(Block(
            title=f"Resource rents fell from {mx.value:.0f}% of GDP ({int(mx.year)}) to {v.value.iloc[-1]:.1f}% "
                  f"({int(v.year.iloc[-1])})",
            fig=line(d, ytitle="Total natural resource rents, % of GDP"), data=d,
            source=apis.stamp("NY.GDP.TOTL.RT.ZS"),
            footnote="Each economy's last non-missing year is used for the ASEAN rank. WDI rents series end earlier "
                     "than most indicators.",
            takeaway=(f"Vietnam ranks {rank.asean(rk)} in ASEAN on resource rents "
                      f"({rk['value']:.1f}% of GDP, {rk['year']})." if rk else ""),
        ))
    m = files.csv("endowments_merged_2019.csv")
    if m is not None:
        cols = {"country": "Economy", "k_per_worker_rel_us": "K/L, % of US", "hc": "Human capital index (PWT)",
                "resource_rents_pct_gdp": "Resource rents, % GDP", "gdp_per_capita_usd": "GDP per capita, US$",
                "arable_land_ha_pc": "Arable land, ha per person", "investment_pct_gdp": "Investment, % GDP"}
        t = m[m.iso3.isin([FOCUS, *peers, "CHN", "PHL", "USA", "JPN", "KOR", "BGD"])][list(cols)].rename(columns=cols)
        t["K/L, % of US"] *= 100
        blocks.append(Block(title="Endowment scorecard, 2019", table=t.round(2),
                            source="Source: Penn World Table and World Bank WDI, endowments_merged_2019.csv."))
    return blocks


# ------------------------------------------------------------------ 4.4
def ho_test() -> list[Block]:
    p = files.csv("ho_style_product_shares_vnm.csv")
    if p is None:
        return [missing("4.4 H–O test", "Needs ho_style_product_shares_vnm.csv.")]
    yy = int(p.year.max())
    groups = ["Textiles", "Manufactures", "Food", "Fuel", "Agricultural Raw Materials", "Raw materials",
              "Intermediate goods", "Consumer goods", "Capital goods"]
    d = p[(p.year == yy) & p.product_name.isin(groups)]
    # Recompute shares over the matching total so exports and imports are comparable:
    tot = files.csv("product_shares_vnm.csv")
    if tot is not None:
        hs = tot[(tot.year == yy) & tot.product_code.isin(HS_SECTIONS)].groupby("flow").value_usd.sum()
        d = d.assign(share=d.value_usd / d.flow.map(hs))
    w = d.pivot_table(index="product_name", columns="flow", values="share").reindex(groups).dropna(how="all") * 100
    fig = go.Figure([
        go.Bar(x=w.index, y=w.get("exports"), name="Share of exports, %", marker_color="#C8102E"),
        go.Bar(x=w.index, y=w.get("imports"), name="Share of imports, %", marker_color="#1F3A68"),
    ])
    fig.update_layout(barmode="group", xaxis_title="Product group (WITS / UNCTAD stage of processing)",
                      yaxis_title=f"Share of Vietnam's goods trade, % ({yy})")
    r = _rca()
    rc = None
    if r is not None:
        ry = int(r.year.max())
        rc = r[(r.year == ry) & r.product_name.isin(["Footwear", "Textiles and Clothing", "Mach and Elec", "Fuels",
                                                       "Minerals", "Chemicals"])]
        rc = rc.pivot(index="product_name", columns="iso3", values="rca").round(2)
    ex, im = w.get("exports"), w.get("imports")
    tex = (ex.get("Textiles"), im.get("Textiles")) if ex is not None and im is not None else (None, None)
    ig = (ex.get("Intermediate goods"), im.get("Intermediate goods")) if ex is not None and im is not None else (None, None)
    verdict = []
    if rc is not None and FOCUS in rc:
        fw, tc, me = (rc[FOCUS].get(k) for k in ["Footwear", "Textiles and Clothing", "Mach and Elec"])
        verdict.append(f"Vietnam is labor-abundant (low K/L, see 4.3) and its highest RCAs are in labor-intensive "
                       f"footwear ({fw}) and textiles & clothing ({tc}): **H–O broadly holds** for these sectors.")
        verdict.append(f"Machinery & electronics also has RCA {me}, which looks capital/skill-intensive, but "
                       + (f"intermediate goods are {ig[1]:.0f}% of imports vs {ig[0]:.0f}% of exports — " if ig[0] else "")
                       + "Vietnam imports components and does the labor-intensive assembly stage, so this is "
                         "consistent with H–O applied to tasks, not products.")
        fu = rc[FOCUS].get("Fuels")
        if fu is not None:
            verdict.append(f"Fuels RCA is only {fu}: Vietnam no longer specializes in resources, unlike Indonesia "
                           f"({rc.get('IDN', pd.Series()).get('Fuels', 'n/a')}).")
    return [
        Block(title=f"4.4 Vietnam imports intermediates and exports finished goods ({yy})", fig=fig,
              data=w.reset_index(), source="Source: WITS (UN Comtrade-based), ho_style_product_shares_vnm.csv; shares "
                                         "recomputed over total HS-section trade.",
              footnote="Electronics exports can look 'high-tech', while the task done in Vietnam is labor-intensive "
                       "assembly with imported parts."),
        Block(title="RCA in labor-, capital- and resource-intensive sectors", table=rc.reset_index() if rc is not None else None,
              source=f"Source: {WITS_RCA}."),
        Block(title="Verdict: does comparative advantage match Heckscher–Ohlin?", text="\n\n".join(verdict)),
    ]


# ------------------------------------------------------------------ 4.5
def exporters() -> list[Block]:
    f = files.csv("exporters_gso.csv")
    if f is None:
        return [Block(title="4.5 How do exporters look? (optional)",
                      text="Not included in this version — awaiting GSO/Enterprise Survey series. "
                           "Section 6 reports that foreign-invested firms supplied 78% of goods exports in 2025 (NSO).")]
    return [Block(title="4.5 Exporters", table=f, source="Source: GSO / Enterprise Survey (team file).")]
