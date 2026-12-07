"""Common page scaffolding: sidebar controls and tab rendering."""
from __future__ import annotations

import streamlit as st

from . import apis
from .config import OPTIONAL_PEERS, PEERS, name
from .ui import notices, render


def peers_control(key: str = "peers", default=None) -> list[str]:
    opts = PEERS + OPTIONAL_PEERS
    return st.sidebar.multiselect("Peers", opts, default=default or PEERS, format_func=name, key=key)


def header(title: str, intro: str = ""):
    apis.NOTICES.clear()
    st.title(title)
    if intro:
        st.markdown(intro)


def tabs(spec: dict):
    """spec: {tab label: callable returning blocks}"""
    ts = st.tabs(list(spec))
    for t, (lab, fn) in zip(ts, spec.items()):
        with t:
            try:
                with st.spinner("Loading data…"):
                    blocks = fn()
                render(blocks)
            except Exception as e:  # keep the rest of the page working
                st.error(f"This tab could not be built: {e}")
    notices()
