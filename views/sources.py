import pandas as pd
import streamlit as st

from lib.config import MANUAL, PROCESSED, RAW

st.title("Sources & methods")
st.markdown("""
### How the data stay up to date
- **Live, when a page loads:** World Bank API (WDI, WGI, LPI, country classifications, Poverty & Inequality Platform)
  and IMF World Economic Outlook (DataMapper API), cached for 24 hours. If a call fails, the app uses the last saved
  copy (`data/snapshot/`) and shows a small notice on the page.
- **Weekly scheduled refresh** (GitHub Actions, `.github/workflows/refresh.yml`): UNDP HDR, OECD TiVA, and a fresh
  snapshot of every live series. The job reruns `pipeline/run_all.py`, commits new files, and Streamlit Cloud
  redeploys automatically.
- **Annual, by hand:** BACI/WITS extracts, Penn World Table, B-READY, LPI 2.0, Transparency International CPI,
  national statistics (NSO), WTO/UNCTAD tables in `data/manual/`.
- Every chart shows its source, series code and data date; takeaway sentences are computed from the data, so the text
  updates with it.

### Methods
- **Rankings:** computed by the team. Global = all economies with data in that year (World Bank aggregates excluded);
  ASEAN = rank among the 11 members (Brunei, Cambodia, Indonesia, Lao PDR, Malaysia, Myanmar, Philippines, Singapore,
  Thailand, Timor-Leste, Vietnam) with data. Ties share the same rank. Regional average = World Bank East Asia &
  Pacific aggregate (EAS).
- **RCA:** Balassa (1965), from WITS. **HHI:** Σ(partner share²). **Gravity:** bivariate OLS on logs, illustrative.
- **GVC:** backward = foreign VA share of gross exports (EXGR_FVASH); forward = domestic VA in partners' exports
  (EXGR_DVAFXSH); position index = ln(1+forward) − ln(1+backward).
""")
st.markdown((MANUAL / "references.md").read_text())

st.markdown("### Data files in this app")
rows = []
for folder, kind in [(PROCESSED, "team / pipeline"), (RAW, "raw download"), (MANUAL, "transcribed from cited documents")]:
    for p in sorted(folder.glob("*.csv")):
        rows.append({"File": p.name, "Folder": folder.name, "Type": kind})
st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
