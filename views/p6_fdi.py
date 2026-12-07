import streamlit as st

from lib.page import header, peers_control, tabs
from lib.sections import s6

header("6 · Foreign direct investment")
peers = peers_control()
show = st.sidebar.checkbox("6.1: show peers", value=False)
tabs({
    "Overview & inflows": lambda: s6.intro() + s6.inflows(peers, show),
    "By source": s6.by_source,
    "By sector": s6.by_sector,
    "Greenfield vs M&A": s6.modes,
    "Motives": s6.motives,
    "Outward FDI": lambda: s6.outward(peers),
})
