"""Chart blocks and how they are drawn in Streamlit.

Each section module returns Blocks; pages render them, and scripts/build_report.py
writes the same Blocks to the Markdown file required by the guidelines.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

from .config import color, name

pio.templates["vn"] = go.layout.Template(pio.templates["simple_white"])
pio.templates["vn"].layout.update(
    font=dict(family="Inter, Arial, sans-serif", size=13),
    xaxis=dict(showgrid=False), yaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
    margin=dict(l=10, r=10, t=60, b=10), hoverlabel=dict(namelength=-1),
)
pio.templates.default = "vn"


@dataclass
class Block:
    title: str                          # states the finding
    fig: go.Figure | None = None
    data: pd.DataFrame | None = None    # offered as CSV download
    source: str = ""
    takeaway: str = ""
    footnote: str = ""
    table: pd.DataFrame | None = None   # shown as a table
    text: str = ""                      # markdown paragraph
    metrics: list = field(default_factory=list)  # [(label, value, help)]
    missing: str = ""                   # shown instead of the chart when data is absent
    key: str = ""


def missing(title: str, what: str) -> Block:
    return Block(title=title, missing=what)


# ----------------------------------------------------------------- figures
def line(df: pd.DataFrame, x="year", y="value", group="iso3", ytitle="", xtitle="Year",
         dashed=("EAS", "WLD", "ASEAN"), log=False, markers=False) -> go.Figure:
    fig = go.Figure()
    order = [g for g in df[group].unique()]
    # draw VNM last so it sits on top
    order = sorted(order, key=lambda g: g == "VNM")
    for g in order:
        d = df[df[group] == g].sort_values(x)
        fig.add_trace(go.Scatter(
            x=d[x], y=d[y], name=name(g), mode="lines+markers" if markers else "lines",
            line=dict(color=color(g), width=3.5 if g == "VNM" else 2,
                      dash="dash" if g in dashed else "solid"),
            hovertemplate=f"{name(g)}<br>%{{x}}: %{{y:,.2f}}<extra></extra>",
        ))
    fig.update_layout(xaxis_title=xtitle, yaxis_title=ytitle)
    if log:
        fig.update_yaxes(type="log")
    return fig


def hbar(df: pd.DataFrame, x: str, y: str, xtitle: str, highlight: str | None = None,
         colors: list | None = None, text_fmt: str = "{:,.1f}") -> go.Figure:
    d = df.sort_values(x)
    cols = colors or ["#C8102E" if (highlight and v == highlight) else "#7A8CA5" for v in d[y]]
    fig = go.Figure(go.Bar(
        x=d[x], y=d[y], orientation="h", marker_color=cols,
        text=[text_fmt.format(v) for v in d[x]], textposition="outside", cliponaxis=False,
        hovertemplate="%{y}: %{x:,.2f}<extra></extra>",
    ))
    fig.update_layout(xaxis_title=xtitle, yaxis_title="", height=max(300, 28 * len(d) + 120),
                      showlegend=False)
    return fig


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:60]


# ----------------------------------------------------------------- streamlit
def render(blocks: list[Block]):
    import streamlit as st

    for i, b in enumerate(blocks):
        st.markdown(f"#### {b.title}")
        if b.missing:
            st.info(b.missing)
            st.divider()
            continue
        if b.text:
            st.markdown(b.text)
        if b.metrics:
            cols = st.columns(len(b.metrics))
            for c, m in zip(cols, b.metrics):
                val, _, note = str(m[1]).partition(" (no data:")
                c.metric(m[0], val, help=m[2] if len(m) > 2 else None)
                if note:
                    c.caption("No data:" + note.rstrip(")"))
        if b.fig is not None:
            st.plotly_chart(b.fig, width="stretch", key=f"fig_{b.key or slug(b.title)}_{i}")
        if b.table is not None:
            st.dataframe(b.table, hide_index=True, width="stretch")
        if b.source:
            st.caption(b.source)
        if b.footnote:
            st.caption(f"Note: {b.footnote}")
        if b.takeaway:
            st.markdown(f"**Takeaway:** {b.takeaway}")
        dl = b.data if b.data is not None else b.table
        if dl is not None and len(dl):
            st.download_button("Download data (CSV)", dl.to_csv(index=False).encode(),
                               file_name=f"{slug(b.title)}.csv", mime="text/csv",
                               key=f"dl_{b.key or slug(b.title)}_{i}")
        st.divider()


def notices():
    """Small notice when a live call fell back to the saved copy."""
    import streamlit as st
    from . import apis

    seen = list(dict.fromkeys(apis.NOTICES))
    if seen:
        with st.expander(f"Data notice: live update unavailable for {len(seen)} source(s)", expanded=False):
            for n in seen:
                st.caption(n)
    apis.NOTICES.clear()
