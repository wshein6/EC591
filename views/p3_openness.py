import streamlit as st

from lib.page import header, peers_control, tabs
from lib.datasources import sidebar_note, table
from lib.sections import s3

header("3 · Openness & trade")
peers = peers_control()
start = st.sidebar.slider("From year", 1990, 2015, 2000)
years = s3._product_shares()
yopts = sorted(years.year.unique().tolist()) if years is not None else [None]
pyear = st.sidebar.selectbox("Product structure: year", yopts, index=len(yopts) - 1)
flow = st.sidebar.radio("Product structure: flow", ["exports", "imports"], horizontal=True)
unit = st.sidebar.radio("Trade balance unit", ["US$ bn", "% of GDP"], horizontal=True)
overlay = st.sidebar.checkbox("3.6: overlay peers (manufactures share)", value=False)
st.caption(sidebar_note("3"))
with st.expander("Which charts use live data and which use WITS files"):
    st.dataframe(table("3"), hide_index=True, width="stretch")
tabs({
    "3.1 Openness": lambda: s3.openness(peers, start),
    "3.2 Trade balance": lambda: s3.balance(start, unit),
    "3.3 Products": lambda: s3.products(pyear, flow),
    "3.4 Partners": s3.partners,
    "3.5 Concentration": s3.concentration,
    "3.6 Evolution": lambda: s3.evolution(peers, max(start, 2003) if start < 2003 else start, overlay),
    "3.7 Gravity": s3.gravity,
})
