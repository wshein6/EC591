# Vietnam country app (EC 591 Country Team Project)

Streamlit + Plotly app built from the team's spec ("EC591 App.docx") and the course guidelines.
Pages: 1 Country profile · 2 Macro & institutions · 3 Openness & trade · 4 Specialization & CA ·
5 Global value chains · 6 FDI · 7 Trade policy · 9 Case study · Data checks · Sources & methods.

## Run it locally
```bash
pip install -r requirements.txt
python -m pipeline.run_all      # optional: pulls HDR, TiVA and a fresh snapshot of the live series
streamlit run app.py
```

## Deploy (gives the app link the guidelines ask for)
1. Push this folder to a GitHub repository.
2. On share.streamlit.io → "Create app" → pick the repo, branch `main`, file `app.py`.
3. The weekly job in `.github/workflows/refresh.yml` refreshes the data every Monday; Streamlit redeploys on each commit.

## Where the data come from
| Kind | Sources | How |
|---|---|---|
| Live (on page load, cached 24 h) | World Bank WDI, WGI, LPI, PIP, country classifications; IMF WEO DataMapper | `lib/apis.py`; falls back to `data/snapshot/` and shows a notice |
| Team files | WITS partner/product/RCA files, PWT endowments, gravity panel | `data/processed/*.csv` (as supplied by the team) |
| Weekly refresh | UNDP HDR, OECD TiVA | `pipeline/fetch_hdr.py`, `pipeline/fetch_tiva.py` |
| By hand | B-READY 2025, LPI 2.0, TI CPI 2025, Penn World Table 11.0 full file | upload to `data/raw/` (see notes on each page) |
| Transcribed tables | NSO, WTO, UNCTAD, IMF numbers in Will's sections | `data/manual/*.csv` (edit numbers there, not in code) |

### Files still needed (pages show a note until they exist)
- `data/raw/bready_2025.csv` — columns `iso3, economy, pillar, topic, score`
- `data/raw/lpi2_2026.csv` — columns `iso3, economy, score`
- TI CPI 2025 Excel → `python -m pipeline.fetch_cpi data/raw/<file>.xlsx` → `data/processed/cpi.csv`
- Penn World Table 11.0 → `data/raw/pwt110.xlsx` (for the long-run GDP per capita chart; WDI is used until then)
- `data/processed/tiva.csv` — written by `pipeline/fetch_tiva.py`

## Markdown file for submission
`python scripts/build_report.py` writes `report/vietnam_country_report.md` (+ chart PNGs; needs `pip install kaleido`).
Re-run it where the APIs are reachable so every rank uses the full country set.
