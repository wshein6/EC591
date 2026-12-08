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
| Weekly refresh | UNDP HDR | `pipeline/fetch_hdr.py` |
| By hand | B-READY 2025, TI CPI 2025, OECD TiVA 2025, Penn World Table 11.0, LPI 2.0 (done) | upload to `data/raw/`, then run the converter in `pipeline/` |
| Transcribed tables | NSO, WTO, UNCTAD, IMF numbers in Will's sections | `data/manual/*.csv` (edit numbers there, not in code) |

### Added by hand (Dec 2026)
- B-READY 2025 → `data/raw/01_B-READY-2025-PILLAR-TOPIC-SCORES.xlsx` → `python -m pipeline.convert_bready <file>` → `data/processed/bready_2025.csv`
- TI CPI 2025 → `data/raw/CPI2025_Results.xlsx` → `python -m pipeline.fetch_cpi <file>` → `data/processed/cpi.csv`
- OECD TiVA 2025 (Data Explorer CSVs EXGR_FVA, EXGR_FVASH, EXGR_DVAFXSH, partner = World) → `python -m pipeline.convert_tiva <folder>` → `data/processed/tiva.csv`
- Penn World Table 11.0 → `pwt110.xlsx` → `python -m pipeline.convert_pwt <file>` → `data/processed/pwt_gdp_pc.csv` (raw files are ~22 MB, kept out of the repo)
- LPI 2.0 → `data/raw/WB_LPI_20_WIDEF.csv` (World Bank Data360, WB_LPI_20) → `python -m pipeline.convert_lpi2 <file>` → `data/processed/lpi2.csv` (six core indicators; LPI 2.0 has no overall score)

### Files still needed (pages show a note until they exist)
- `data/raw/hdr_composite.csv` — UNDP HDR composite indices (`python -m pipeline.fetch_hdr`)
- `data/processed/tiva_fva_origin.csv` — TiVA EXGR_FVA for Vietnam by source economy (Data Explorer: reference area Viet Nam, partner = all economies, industry = total) for the "where foreign content comes from" chart in 5.4

## Markdown file for submission
`python scripts/build_report.py` writes `report/vietnam_country_report.md` (+ chart PNGs; needs `pip install kaleido`).
Re-run it where the APIs are reachable so every rank uses the full country set.
