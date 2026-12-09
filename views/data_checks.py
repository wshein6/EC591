import streamlit as st

from lib import apis
from lib.checks import all_checks
from lib.ui import notices

apis.NOTICES.clear()
st.title("Data checks")
st.markdown("Numbers in the spec doc are what we expected from published sources. The app always uses the data; "
            "this page lists where the data differ, or where a needed file is still missing.")
with st.spinner("Running checks…"):
    t = all_checks()
st.dataframe(t, hide_index=True, width="stretch")
c = t.Status.value_counts()
st.caption(" · ".join(f"{k}: {v}" for k, v in c.items()))
st.download_button("Download checks (CSV)", t.to_csv(index=False).encode(), "data_checks.csv", "text/csv")
notices()
if apis.ERRORS:
    with st.expander(f"Technical log: {len(apis.ERRORS)} live call(s) failed this session"):
        for k, v in apis.ERRORS.items():
            st.caption(f"{k}: {v}")
