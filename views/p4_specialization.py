import streamlit as st

from lib.page import header, peers_control, tabs
from lib.datasources import sidebar_note, table
from lib.sections import s4

header("4 · Specialization & comparative advantage")
peers = peers_control(default=["THA", "MYS", "IDN", "CHN"])
ys = s4.years() or [None]
year = st.sidebar.selectbox("RCA year", ys, index=len(ys) - 1)
st.caption(sidebar_note("4"))
with st.expander("Which charts use live data and which use WITS files"):
    st.dataframe(table("4"), hide_index=True, width="stretch")
tabs({
    "4.1 RCA vs peers": lambda: s4.rca_peers(peers, year),
    "4.2 Shift over the decade": s4.rca_shift,
    "4.3 Endowments": lambda: s4.endowments(peers),
    "4.4 H–O test": s4.ho_test,
    "4.5 Exporters": s4.exporters,
})
