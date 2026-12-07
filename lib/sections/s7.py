"""Section 7 · Trade policy & major agreements (Will's section)."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from .. import apis, files
from ..common import pick
from ..config import FOCUS
from ..ui import Block, hbar, line


def tariffs(peers: list[str]) -> list[Block]:
    t = files.manual("tariffs.csv")
    a = files.manual("tariff_averages.csv")
    tv, av = t.set_index("measure")["value"], a.set_index("measure")["pct"]
    fig = hbar(a, "pct", "measure", "Tariff rate, %", highlight="Peak tariff", text_fmt="{:.1f}%")
    blocks = [Block(
        title=(f"7.1 WTO member since {tv['WTO member since']}; simple average MFN applied tariff "
               f"{av['MFN applied: simple average (HS6 2024)']:.1f}% (2024), peaks up to {av['Peak tariff']:.0f}%"),
        fig=fig, table=t.rename(columns={"measure": "Measure", "value": "Value", "source": "Citation"}),
        source="Source: WTO Tariff & Trade Data profile (n.d.-c, n.d.-d); WTO Trade Policy Review of Viet Nam (2026a).",
        takeaway=("Peak tariffs fall on cigarettes, cane or beet sugar, cigars, worn clothing and textiles, unmanufactured "
                  "tobacco, birds' eggs, motorcycles and certain motor vehicles (WTO, 2026a)."))]
    df = apis.wdi("TM.TAX.MRCH.SM.AR.ZS", start=2000)
    d = pick(df, [FOCUS, *peers], 2000)
    if len(d):
        blocks.append(Block(
            title="Applied tariff trend, Vietnam vs peers", fig=line(d, ytitle="Applied tariff, simple mean, all products, %",
                                                                     markers=True),
            data=d, source=apis.stamp("TM.TAX.MRCH.SM.AR.ZS"),
            footnote="WDI's applied rate includes preferential rates, so it is lower than the MFN average above."))
    return blocks


def ptas() -> list[Block]:
    p = files.manual("ptas.csv").sort_values("year")
    pal = {"Goods + services + investment": "#C8102E", "Goods + services": "#1F3A68", "Goods": "#E0A100"}
    fig = go.Figure()
    for k, g in p.groupby("scope_group"):
        fig.add_trace(go.Scatter(x=g.year, y=g.agreement, mode="markers", name=k,
                                 marker=dict(size=14, color=pal.get(k), symbol="diamond"),
                                 customdata=g[["partners", "in_force"]],
                                 hovertemplate="%{y} (%{customdata[1]})<br>%{customdata[0]}<extra></extra>"))
    fig.update_layout(xaxis_title="Year of entry into force for Vietnam", yaxis_title="",
                      height=520, yaxis=dict(categoryorder="array", categoryarray=p.agreement.tolist()))
    n_deep = int((p.scope_group == "Goods + services + investment").sum())
    return [Block(
        title=f"7.2 {len(p)} preferential trade agreements in force; {n_deep} cover goods, services and investment",
        fig=fig, table=p.drop(columns=["year", "scope_group"]).rename(columns=str.capitalize),
        source="Source: WTO Trade Policy Reviews (2021, 2026c); WTO RTA database; UNCTAD IIA Navigator.",
        footnote="Scope colour: goods only (amber), goods + services (navy), goods + services + investment (red).",
        takeaway=f"Most agreements since 2015 are deep (CPTPP, EVFTA, UKVFTA, RCEP); the newest is "
                 f"{p.iloc[-1].agreement} ({p.iloc[-1].in_force}).")]


def bloc() -> list[Block]:
    return [Block(title="7.3 Regional integration bloc: ASEAN is a free trade area", text="""
Vietnam belongs to **ASEAN**, which it joined in 1995, and has been in the ASEAN Free Trade Area since 1993 (WTO Center Vietnam, n.d.). In terms of integration stage, ASEAN is an **FTA**, distinct from a customs union or common market.

- **ASEAN Economic Community (AEC):** adds partial liberalization of services, investment and skilled-labor mobility with no common external tariff, stopping short of a customs union.
- **RCEP and CPTPP:** mega-regional FTAs (WTO Center Vietnam, n.d.).
- **Eurasian Economic Union:** Vietnam has an FTA with this customs union, in force since 2016, but is not a member (WTO Center Vietnam, n.d.).
""")]


def ntms() -> list[Block]:
    n = files.manual("ntm_composition.csv")
    fig = hbar(n, "share_pct", "type", "Share of Vietnam's NTMs, %", highlight=None,
               colors=["#1F3A68", "#C8102E", "#C8102E"], text_fmt="{:.1f}%")
    fig.update_traces(customdata=n.sort_values("share_pct")["count"],
                      hovertemplate="%{y}: %{customdata} measures (%{x:.1f}%)<extra></extra>")
    return [Block(
        title="7.4 SPS and TBT make up about three quarters of Vietnam's NTMs", fig=fig, data=n,
        source="Source: Vo, Nguyen & Tran (2016), in Ing, Fernandez de Cordoba & Cadot (eds.), Non-tariff measures in "
               "ASEAN (ERIA–UNCTAD), based on UNCTAD TRAINS.",
        text=("**NTM counts:** Vietnam ranked fifth in ASEAN by total number of NTMs in 2020, based on UNCTAD TRAINS "
              "data (CARI ASEAN Research and Advocacy, 2020).\n\n"
              "**Import licensing:** the 2026 TPR describes the regime as opaque, with WTO notifications on import "
              "licensing and quantitative restrictions pending for some time (WTO, 2026a). Imports of e-cigarettes and "
              "heated tobacco are banned (WTO, 2026a).\n\n"
              "**Concerns raised by WTO members:** import licensing, border clearance and approval procedures, technical "
              "regulations, and SPS measures including food safety (WTO, 2026b).\n\n"
              "**SPS and TBT trade concerns:** 3 new SPS concerns (facility listing and registration) and 11 new specific "
              "trade concerns in the TBT Committee were raised over the review period (WTO, 2026a)."))]


def bits() -> list[Block]:
    tot = files.manual("bit_totals.csv")
    b = files.manual("bits.csv")
    b["n"] = b.partners.str.split(";").str.len()
    inf = b[b.status == "In force"]
    fig = hbar(inf, "n", "region", "Number of BITs in force", colors=["#1F3A68"] * len(inf), text_fmt="{:.0f}")
    tbl = b.drop(columns="n").rename(columns={"region": "Region", "status": "Status", "partners": "Partners",
                                              "source": "Citation"})
    tbl["Partners"] = tbl["Partners"].str.replace(";", ",")
    t = tot.set_index("status")["count"]
    return [Block(
        title=f"7.5 Vietnam has signed {t.sum()} BITs: about {t['In force']} in force",
        fig=fig, table=tbl, source="Source: UNCTAD International Investment Agreements Navigator: Viet Nam (n.d.-b).",
        metrics=[(k, str(v)) for k, v in t.items()],
        footnote=f"Partner lists by region sum to {int(inf.n.sum())}; UNCTAD's headline count is about {t['In force']}.",
        text=("**United States:** there is no BIT; the relationship runs through the 2007 Trade and Investment Framework "
              "Agreement and the 2001 Bilateral Trade Agreement (UNCTAD, n.d.-b; USTR, 2025).\n\n"
              "**EU:** the EU–Vietnam Investment Protection Agreement (EVIPA), signed in 2019, will replace member-state "
              "BITs but enters into force only after all 27 member states ratify it (European Commission, n.d.). Twenty "
              "member states ratified it (Sénat, 2026).\n\n"
              "Investment chapters also sit inside CPTPP, RCEP, UKVFTA, VKFTA, VJEPA, the ASEAN Comprehensive Investment "
              "Agreement and the ASEAN+1 investment agreements, which UNCTAD counts as \"treaties with investment "
              "provisions\" (UNCTAD, n.d.-b)."))]


def sez() -> list[Block]:
    t = files.manual("sez_indicators.csv")
    return [Block(
        title="7.6 Industrial parks and economic zones are the main channel for manufacturing FDI",
        table=t.rename(columns={"indicator": "Indicator", "value": "Value", "source": "Citation"}),
        text=("Manufacturing activity is concentrated primarily in industrial parks and economic zones (WTO, 2026c).\n\n"
              "**Incentives:** zones and priority sectors include corporate income tax holidays or deductions, customs "
              "duty exemptions, preferential loans and credit guarantees, and land rental support (WTO, 2026a). The "
              "2025 Law on Investment extended these to semiconductors, renewable energy and strategic technologies "
              "(WTO, 2026a)."),
        source="Sources: UNCTAD (2025); NSO (2026a); WTO (2026a, 2026c).")]


def controversies() -> list[Block]:
    t = files.manual("us_tariff_timeline.csv")
    return [
        Block(title="7.7 The US tariff regime of 2 April 2025 is the main recent controversy",
              text="The most salient trade-policy issues of the last two years all relate to the United States tariff "
                   "regime introduced on 2 April 2025. Timeline of the Vietnamese response:",
              table=t.rename(columns={"date": "Date", "event": "Event", "source": "Citation"}),
              source="Sources: IMF (2025) Article IV; WTO (2026a, 2026c)."),
        Block(title="Capital controls, ownership limits and SOEs", text="""
- Foreign exchange is managed by the State Bank of Vietnam, with the đồng trading within a ±5% band around a central rate (IMF, 2025; WTO, 2026c).
- Foreign ownership in commercial banks is capped at 30% (WTO, 2026c), but the limit was adjusted for banks that take over weak lenders under compulsory transfers (WTO, 2026a).
- The State Bank has carried out compulsory transfers of four weak banks (SBV, 2025) and took over Saigon Commercial Bank (SCB) in 2022, which still needs a restructuring plan (IMF, 2025).
- **State-owned enterprises:** Vietnam had 843 SOEs with direct state capital in 2024, contributing about 29% of GDP in 2025 (WTO, 2026a). No SOE completed equitization under the 2022–2025 plan (WTO, 2026a).
"""),
    ]
