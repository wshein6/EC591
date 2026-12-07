"""Section 9 · Case study: the US–Shrimp anti-dumping disputes (Will's section)."""
from __future__ import annotations

import plotly.graph_objects as go

from .. import files
from ..ui import Block


def overview() -> list[Block]:
    return [Block(title="Distinctive episode: the US–Shrimp anti-dumping disputes at the WTO", text=(
        "Vietnam's distinctive WTO episode is its pair of disputes against US anti-dumping duties on frozen warmwater "
        "shrimp: **US – Shrimp (DS404)**, filed in 2010, and **US – Shrimp II (DS429)**, filed in 2012 (WTO, n.d.-b, "
        "n.d.-c). Vietnam was the complainant in both. It won key findings against the US \"zeroing\" method and against "
        "the single rate the US applies to Vietnam as a non-market economy (NME), and the two sides settled both cases "
        "in July 2016 (WTO, n.d.-b, n.d.-c)."))]


def context() -> list[Block]:
    return [Block(title="9.1 Dispute context", text="""
- **DS404:** Vietnam challenged the US Department of Commerce's anti-dumping determinations on frozen warmwater shrimp. It targeted zeroing, limits on how many exporters were examined individually, the "all others" rate, and the Vietnam-wide entity rate (WTO, n.d.-b).
- **DS429:** Vietnam challenged later administrative reviews and the first five-year sunset review of the duties. It also challenged the US practice of applying an NME-wide entity rate, US refusals to revoke the duties for certain companies, and Section 129(c)(1) of the Uruguay Round Agreements Act (WTO, n.d.-c).
- **Third parties:** the EU, Japan, Korea, Mexico and Thailand reserved third-party rights in DS404, and China and India joined later (WTO, n.d.-b).
""")]


def timeline() -> list[Block]:
    t = files.manual("shrimp_timeline.csv")
    return [Block(title="9.2 Timeline, 2010–2016", table=t.rename(columns={"date": "Date", "event": "Event",
                                                                          "source": "Citation"}),
                  source="Source: WTO dispute settlement case pages DS404 and DS429.")]


def findings() -> list[Block]:
    return [Block(title="9.3 Findings", text="""
- **Zeroing:** in DS404 the panel found US zeroing in two administrative reviews inconsistent with the Anti-Dumping Agreement, and simple zeroing in administrative reviews inconsistent as a methodology (WTO, n.d.-b). In DS429 zeroing in three reviews was again found inconsistent, but Vietnam's claim against zeroing "as such" failed after a 2012 change in the US method (WTO, n.d.-c).
- **Vietnam-wide (NME) entity rate:** the DS404 panel found the rate applied to the Vietnam-wide entity inconsistent with Articles 6.8 and 9.4 (WTO, n.d.-b). In DS429 the NME-wide entity rate practice itself was found inconsistent "as such" with Articles 6.10 and 9.2 (WTO, n.d.-c).
- **Sunset review:** the US breached Article 11.3 by relying on WTO-inconsistent margins when deciding to keep the duties (WTO, n.d.-c).
- **What Vietnam lost:** its claims on limiting the number of exporters examined (DS404) and on Section 129(c)(1), which the Appellate Body also rejected (WTO, n.d.-b, n.d.-c).
""")]


def effects() -> list[Block]:
    e = files.manual("shrimp_exports.csv")
    ind = files.manual("shrimp_indicators.csv")
    us = files.manual("shrimp_us_share.csv")
    fig = go.Figure(go.Scatter(x=e.year, y=e.value_usd_m, mode="lines+markers+text",
                               text=[f"${v:,.0f} m" for v in e.value_usd_m], textposition="top center",
                               line=dict(color="#C8102E", width=3), marker=dict(size=10), name="Frozen shrimp exports"))
    for x0, x1, lab in [(2010, 2016, "DS404 / DS429 disputes")]:
        fig.add_vrect(x0=x0, x1=x1, fillcolor="#1F3A68", opacity=0.08, line_width=0,
                      annotation_text=lab, annotation_position="top left")
    fig.update_layout(xaxis_title="Year", yaxis_title="Vietnam's frozen shrimp (HS 030613) exports, US$ millions",
                      yaxis_rangemode="tozero")
    fig2 = go.Figure(go.Bar(x=us["product"] + " (" + us.year.astype(str) + ")", y=us.vietnam_share_pct,
                            marker_color=["#C8102E", "#1F3A68"],
                            text=[f"{v}% (rank {r})" for v, r in zip(us.vietnam_share_pct, us.vietnam_rank)],
                            textposition="outside"))
    fig2.update_layout(yaxis_title="Vietnam's share of US imports, %", xaxis_title="")
    g = (e.value_usd_m.iloc[-1] / e.value_usd_m.iloc[0] - 1) * 100
    return [
        Block(title=f"9.4 Exports kept growing under the duties: +{g:.0f}% from {e.year.iloc[0]} to {e.year.iloc[-1]}",
              fig=fig, data=e, source="Source: World Bank WITS (UN Comtrade), Vietnam trade summaries 2003, 2005, 2007 and "
                                      "frozen shrimp exports by country 2019.",
              footnote="Only the years reported in WITS country summaries are plotted; points are joined for "
                       "readability.",
              takeaway=f"Vietnam's frozen shrimp exports rose from ${e.value_usd_m.iloc[0]:,} m in {e.year.iloc[0]} to "
                       f"${e.value_usd_m.iloc[-1]:,} m in {e.year.iloc[-1]} (World Bank, n.d.-a, n.d.-e)."),
        Block(title="The US frozen market became less important; prepared shrimp took over", fig=fig2,
              table=ind.rename(columns={"indicator": "Indicator", "value": "Value", "source": "Citation"}),
              source="Source: World Bank WITS (n.d.-a to n.d.-g); Observatory of Economic Complexity (n.d.).",
              takeaway="By 2023 Vietnam supplied only 5.7% of US frozen shrimp imports, but it was the top US supplier of "
                       "prepared shrimp in 2018 and the world's largest exporter of it in 2024 (OEC, n.d.)."),
    ]
