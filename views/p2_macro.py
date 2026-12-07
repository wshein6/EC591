import streamlit as st

from lib.config import name
from lib.page import header, peers_control, tabs
from lib.sections import s2

header("2 · Macro & institutions")
peers = peers_control()
basis = st.sidebar.radio("GDP basis", ["Current US$", "PPP"], horizontal=True)
start = st.sidebar.slider("GDP from year", 1990, 2015, 2005)
pov = st.sidebar.radio("Poverty line", ["$2.15", "$3.00"], horizontal=True,
                       help="$2.15/day (2017 PPP) is the guideline's line; $3.00/day (2021 PPP) is the World Bank's "
                            "line since June 2025.")
radar_peer = st.sidebar.selectbox("Governance radar peer", peers or ["THA"], format_func=name)
tabs({
    "GDP & growth": lambda: s2.gdp(peers, basis, start),
    "Poverty & inequality": lambda: s2.poverty(peers, pov),
    "Business climate": lambda: s2.business(peers),
    "Governance": lambda: s2.governance(radar_peer),
    "Corruption": lambda: s2.corruption(peers),
    "Logistics": lambda: s2.logistics(peers),
    "Scorecard": s2.scorecard,
})
