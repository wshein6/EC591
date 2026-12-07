"""Section 6 · Foreign direct investment (Will's section)."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from .. import apis, files, rank
from ..common import pick
from ..config import FOCUS
from ..ui import Block, hbar, line, missing

NSO_C = ("Source: National Statistics Office of Viet Nam (2026c), Statistical summary yearbook 2025; "
         "registered capital of valid projects at end-2025.")


def _hl():
    return files.manual("fdi_headline.csv")


def intro() -> list[Block]:
    h = _hl().set_index(["indicator", "unit"])["value"]
    return [Block(
        title="Overview",
        text=(f"FDI inflows have run at roughly 4–5% of GDP every year since 2010 and reached "
              f"US${h[('FDI inflows', 'US$ bn')]:.2f} billion in 2025 (UNCTAD, 2026; World Bank, 2026). The inward stock "
              f"was US${h[('Inward FDI stock', 'US$ bn')]:.1f} billion in 2025, about half of GDP, while Vietnam's own "
              f"outward stock was only US${h[('Outward FDI stock', 'US$ bn')]:.1f} billion (UNCTAD, 2026)."),
        metrics=[("FDI inflows, 2025", f"US${h[('FDI inflows', 'US$ bn')]:.2f} bn"),
                 ("Inward FDI stock, 2025", f"US${h[('Inward FDI stock', 'US$ bn')]:.1f} bn"),
                 ("Outward FDI stock, 2025", f"US${h[('Outward FDI stock', 'US$ bn')]:.1f} bn")],
        source="Source: UNCTAD World Investment Report 2026 annex tables; World Bank WDI.")]


# ------------------------------------------------------------------ 6.1
def fdi_ratio():
    """FDI net inflows, % of GDP (WDI); if missing, computed from inflows and GDP in US$."""
    df = apis.wdi("BX.KLT.DINV.WD.GD.ZS")
    src = apis.stamp("BX.KLT.DINV.WD.GD.ZS")
    if df.empty:
        f, g = apis.wdi("BX.KLT.DINV.CD.WD"), apis.wdi("NY.GDP.MKTP.CD")
        df = f.merge(g[["iso3", "year", "value"]], on=["iso3", "year"], suffixes=("_f", "_g"))
        df["value"] = df.value_f / df.value_g * 100
        df = df[["iso3", "country", "year", "value"]]
        src = ("Source: World Bank WDI, BX.KLT.DINV.CD.WD / NY.GDP.MKTP.CD, computed by the team; "
               + apis.stamp("BX.KLT.DINV.CD.WD").split("; ", 1)[-1])
    return df, src


def inflows(peers: list[str], show_peers: bool = False, start: int = 2010) -> list[Block]:
    df, src = fdi_ratio()
    if df.empty:
        return [missing("6.1 FDI inflows", "No WDI FDI data.")]
    d = pick(df, [FOCUS, *(peers if show_peers else [])], start)
    vn = d[d.iso3 == FOCUS].sort_values("year")
    avg = vn.value.mean()
    fig = line(d, ytitle="FDI, net inflows, % of GDP", markers=True)
    fig.add_hline(y=avg, line_dash="dash", line_color="#666",
                  annotation_text=f"{int(vn.year.min())}–{str(int(vn.year.max()))[-2:]} average {avg:.1f}%",
                  annotation_position="top left")
    lo, hi = vn.loc[vn.value.idxmin()], vn.loc[vn.value.idxmax()]
    for r, lab in [(hi, f"{hi.value:.1f}% (high)"), (lo, f"{lo.value:.1f}% (low)"), (vn.iloc[-1], f"{vn.value.iloc[-1]:.1f}%")]:
        fig.add_annotation(x=r.year, y=r.value, text=lab, showarrow=False, yshift=14, font=dict(size=12))
    fig.update_yaxes(rangemode="tozero")
    rk = rank.ranks(df, apis.economies() or None, FOCUS, same_year=True)
    return [Block(
        title=f"6.1 FDI inflows have held at about {vn.value.min():.0f}–{vn.value.max():.0f}% of GDP since {int(vn.year.min())}",
        fig=fig, data=d,
        source=src + ". Will's original series: UNCTAD (2016, 2026) inflows divided "
               "by World Bank (2026) GDP.",
        footnote="Series starts in 2010 because the World Bank's GDP series for Vietnam breaks between 2009 and 2010 "
                 "after the GDP revision. Toggle peers in the sidebar.",
        metrics=[("Latest", f"{vn.value.iloc[-1]:.1f}% of GDP ({int(vn.year.iloc[-1])})"),
                 (f"Average since {int(vn.year.min())}", f"{avg:.1f}%"),
                 ("Global rank", f"{rk['global_rank']} of {rk['global_n']}" if rk else "n/a"),
                 ("ASEAN rank", f"{rk['asean_rank']} of {rk['asean_n']}" if rk else "n/a")],
        takeaway=(f"Inflows stayed within a narrow band, peaking in {int(hi.year)} and dipping only in {int(lo.year)}, "
                  f"so the 2025 US tariff shock has not yet shown up in the ratio."))]


# ------------------------------------------------------------------ 6.2 / 6.3
def _share_chart(df, label_col, title, xtitle="Share of registered FDI capital in valid projects, %"):
    d = df.copy()
    fig = hbar(d, "share_pct", label_col, xtitle, highlight=d.iloc[0][label_col], text_fmt="{:.1f}%")
    fig.update_traces(customdata=d.sort_values("share_pct").registered_capital_usd_bn,
                      hovertemplate="%{y}: %{x:.1f}% (US$%{customdata:.1f} bn)<extra></extra>")
    return fig


def by_source() -> list[Block]:
    d = files.manual("fdi_by_source.csv")
    h = _hl().set_index("indicator")["value"]
    t = d.rename(columns={"source_economy": "Source", "projects": "Projects",
                          "registered_capital_usd_bn": "Registered capital (US$ bn)", "share_pct": "Share, %",
                          "source": "Citation"})
    return [Block(
        title=f"6.2 East Asian investors dominate: {d.source_economy.iloc[0]} {d.share_pct.iloc[0]}%, "
              f"{d.source_economy.iloc[1]} {d.share_pct.iloc[1]}%, {d.source_economy.iloc[2]} {d.share_pct.iloc[2]}%",
        fig=_share_chart(d, "source_economy", ""), table=t, source=NSO_C,
        text=(f"Of the US${h['Registered FDI capital in valid projects']:.1f} billion of registered FDI capital in "
              "projects still valid at the end of 2025, South Korea, Singapore and Japan lead."),
        takeaway=(f"Recent flows: Singapore was the largest source over 2020–2025 with "
                  f"{h['Singapore share of registered FDI 2020–2025']}% of the total, followed by China and Hong Kong, "
                  f"China (WTO, 2026c). In 2025 alone, Singapore registered US${h['Singapore registered FDI']} bn and "
                  f"China US${h['China registered FDI']} bn (NSO, 2026c)."))]


def by_sector() -> list[Block]:
    d = files.manual("fdi_by_sector.csv")
    h = _hl().set_index("indicator")["value"]
    t = d.rename(columns={"sector": "Sector", "projects": "Projects", "registered_capital_usd_bn":
                          "Registered capital (US$ bn)", "share_pct": "Share, %", "source": "Citation"})
    return [Block(
        title=f"6.3 Manufacturing holds {d.share_pct.iloc[0]}% of registered FDI capital, far ahead of real estate "
              f"({d.share_pct.iloc[1]}%)", fig=_share_chart(d, "sector", ""), table=t, source=NSO_C,
        takeaway=(f"New flows tilt the same way: manufacturing took {h['Manufacturing share of newly registered FDI']:.0f}% "
                  f"of newly registered FDI capital in 2024 and real estate "
                  f"{h['Real estate share of newly registered FDI']:.0f}% (WTO, 2026c)."))]


# ------------------------------------------------------------------ 6.4
def modes() -> list[Block]:
    d = files.manual("fdi_modes_2025.csv")
    main = d[d.is_subitem == 0]
    fig = go.Figure([go.Bar(x=[r.usd_bn], y=["2025"], orientation="h", name=r.component,
                            marker_color=c, text=f"{r.share_pct}%", textposition="inside")
                     for r, c in zip(main.itertuples(), ["#C8102E", "#E8808F", "#1F3A68"])])
    fig.update_layout(barmode="stack", xaxis_title="Foreign capital registered in 2025, US$ billions", height=260)
    tot = main.usd_bn.sum()
    ma = main[main.component.str.startswith("Capital contributions")].iloc[0]
    return [Block(
        title=f"6.4 Greenfield and expansion dominate: only {ma.share_pct}% came through share purchases",
        fig=fig, table=d.drop(columns="is_subitem").rename(columns={"component": "Component, 2025", "usd_bn": "US$ bn",
                                                                    "share_pct": "Share, %", "source": "Citation"}),
        source="Source: National Statistics Office of Viet Nam (2026a), press release on 2025 socio-economic situation.",
        footnote="Capital contributions and share purchases are the statistics office's closest measure of M&A; "
                 f"of which US${d[d.is_subitem == 1].usd_bn.iloc[0]} bn were share purchases with no new charter capital.",
        takeaway=f"Of US${tot:.2f} bn registered in 2025, {100 - ma.share_pct:.1f}% was new projects or "
                 "additional capital (greenfield/expansion).")]


# ------------------------------------------------------------------ 6.5
def motives() -> list[Block]:
    h = _hl().set_index("indicator")["value"]
    s = files.manual("fdi_by_sector.csv").set_index("sector")["share_pct"]
    return [Block(title="6.5 What are foreign firms looking for?", text=f"""
The pattern points mainly to **efficiency-seeking** investment: foreign firms use Vietnam as a low-cost manufacturing and export base. This reading is Will's interpretation of the figures above.

- **An export platform:** manufacturing holds {s['Manufacturing']}% of registered FDI capital (NSO, 2026c), and foreign-invested firms supplied {h["Foreign-invested firms' share of goods exports"]}% of Vietnam's goods exports in 2025 (NSO, 2026c). Firms come to produce for world markets, reaching them through the agreements in Section 7.
- **Regional supply chains:** the main investors are East Asian manufacturing economies (6.2), which suggests Vietnam is being built into regional production networks rather than served as a final market.
- **Some market-seeking:** real estate ({s['Real estate']}%) and wholesale and retail trade ({s['Wholesale and retail trade']}%) serve Vietnam's growing domestic demand (NSO, 2026c).
- **Infrastructure:** electricity, gas and steam take {s['Electricity, gas and steam']}% (NSO, 2026c), reflecting the power needs of an industrializing economy.
- **Little resource-seeking:** extractives are not among the leading categories, unlike FDI patterns in commodity exporters.
""")]


# ------------------------------------------------------------------ 6.6
def outward(peers: list[str]) -> list[Block]:
    h = _hl().set_index(["indicator", "unit"])["value"]
    hh = _hl().set_index("indicator")["value"]
    blocks = []
    df = apis.wdi("BM.KLT.DINV.WD.GD.ZS")
    if len(df):
        d = pick(df, [FOCUS, *peers], 2010)
        blocks.append(Block(
            title="6.6 Vietnam's outward FDI is tiny relative to GDP", fig=line(d, ytitle="FDI, net outflows, % of GDP",
                                                                              markers=True),
            data=d, source=apis.stamp("BM.KLT.DINV.WD.GD.ZS"),
            text=(f"Vietnam does invest abroad, but on a small scale. Its outward FDI stock was "
                  f"US${h[('Outward FDI stock', 'US$ bn')]} billion in 2025, about {h[('Outward FDI stock', '% of GDP')]}% "
                  f"of GDP, against an inward stock of US${h[('Inward FDI stock', 'US$ bn')]} billion "
                  "(UNCTAD, 2026; World Bank, 2026).")))
    of = files.manual("fdi_outflows.csv")
    blocks.append(Block(
        title="Outflows are small and volatile",
        text="Flows: " + ", ".join(f"US${r.outflows_usd_bn} bn in {r.year}" for r in of.itertuples())
             + " (UNCTAD, 2026; World Bank, 2026). Registered outward investment: valid outward projects totalled "
               f"US${hh['Valid outward projects registered capital']} billion at the end of 2025, across "
               f"{int(hh['Valid outward projects']):,} projects (NSO, 2026c). In 2025, Vietnamese investors registered "
               f"US${hh['New and additional outward capital registered']} billion of new and additional outward capital "
               "(NSO, 2026b)."))
    dest = files.manual("ofdi_by_destination.csv")
    sec = files.manual("ofdi_by_sector.csv")
    for d, col, lab in [(dest, "destination", "Destination"), (sec, "sector", "Sector")]:
        fig = hbar(d, "share_pct", col, "Share of registered outward capital in valid projects, %",
                   highlight=d.iloc[0][col], text_fmt="{:.1f}%")
        blocks.append(Block(
            title=f"Outward FDI by {lab.lower()}: {d.iloc[0][col]} leads with {d.iloc[0].share_pct}%", fig=fig,
            table=d.rename(columns={col: lab, "registered_capital_usd_bn": "Registered capital (US$ bn)",
                                    "share_pct": "Share, %", "source": "Citation"}),
            source="Source: National Statistics Office of Viet Nam (2026c), end-2025 valid outward projects."))
    blocks.append(Block(
        title="Is outward FDI a significant source of income?",
        text=("Vietnamese firms invest mostly in neighbouring Laos and Cambodia and in resource sectors (mining, "
              "agriculture, energy), plus telecoms, the mirror image of the manufacturing-led FDI coming in. With "
              f"outward stock under 3% of GDP, returns on outward FDI are not a significant source of national income. "
              "The IMF balance-of-payments primary-income series would size them, but it has not been pulled.")))
    return blocks
