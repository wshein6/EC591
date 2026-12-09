"""Vietnam country app — EC591 country team project. Run: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Vietnam: trade & FDI profile", page_icon="🇻🇳", layout="wide")

pages = [
    st.Page("views/p1_profile.py", title="1 · Country profile", default=True),
    st.Page("views/p2_macro.py", title="2 · Macro & institutions"),
    st.Page("views/p3_openness.py", title="3 · Openness & trade"),
    st.Page("views/p4_specialization.py", title="4 · Specialization & CA"),
    st.Page("views/p5_gvc.py", title="5 · Global value chains"),
    st.Page("views/p6_fdi.py", title="6 · FDI"),
    st.Page("views/p7_policy.py", title="7 · Trade policy"),
    st.Page("views/p9_case.py", title="8 · Case study"),
    st.Page("views/data_checks.py", title="Data checks"),
    st.Page("views/sources.py", title="Sources & methods"),
]
nav = st.navigation(pages)
st.sidebar.caption("EC591 Country Team Project · Vietnam. Live data: World Bank and IMF APIs, refreshed every 24 h. "
                   "Sections 3–4 also use the team's WITS CSV files (partners, products, RCA, gravity), updated by hand; "
                   "each chart names its source.")
nav.run()
