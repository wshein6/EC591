# Sources and references

Every chart's caption names its source and series code. Full references, as compiled by the team:

## Sections 3–4 (Naehal): data sources

| Need | Source |
|------|--------|
| Openness, GDP, BoP, export composition, rents | World Bank WDI |
| Partners, product groups, RCA | WITS (UN Comtrade–based) |
| Capital–labor | Penn World Table |
| Distance (gravity) | CEPII Gravity or distances already stored in `gravity_panel_vnm.csv` |

Offline rebuild scripts (optional): `pipeline/01_fetch_wdi.py`, `pipeline/02_fetch_wits_partners_products.py`.

## Sections 3–4 (Naehal): references

- Balassa, B. (1965). Trade liberalisation and 'revealed' comparative advantage. The Manchester School.
- Lall, S. (2000). The technological structure and performance of developing country manufactured exports, 1985–98. Oxford Development Studies.
- Hidalgo, C. & Hausmann, R. (2009). The building blocks of economic complexity. PNAS.
- Dalum, B., Laursen, K. & Villumsen, G. (1998). Structural change in OECD export specialisation patterns. International Review of Applied Economics.
- Shirotori, M., Tumurchudur, B. & Cadot, O. (2010). Revealed factor intensity indices at the product level. UNCTAD.
- Koopman, R., Wang, Z. & Wei, S.-J. (2014). Tracing value-added and double counting in gross exports. AER.
- Johnson, R. (2014). Five facts about value-added exports. JEP. (EC 591 syllabus)
- Anderson, J. & van Wincoop, E. (2003). Gravity with gravitas. AER. (EC 591 syllabus)
- Santos Silva, J. & Tenreyro, S. (2006). The log of gravity. REStat.
- Head, K. & Mayer, T. (2014). Gravity equations: workhorse, toolkit, and cookbook. Handbook of International Economics.
- Disdier, A.-C. & Head, K. (2008). The puzzling persistence of the distance effect on bilateral trade. REStat.
- Feenstra & Taylor, chapters 3–4 (Heckscher–Ohlin). Kikuchi (2025), skill abundance. (EC 591 syllabus)
- Melitz, M. (2003). Econometrica. Bernard, Jensen, Redding & Schott (2007). Firms in international trade. JEP.
- Data: CEPII BACI and Gravity; UN Comtrade; WITS; OEC; World Bank WDI; Penn World Table; UNCTADstat; OECD TiVA; GSO Vietnam.

## Sections 1, 2, 5 (Anjali): sources

| Source | Used for | Link (checked Dec 2026) |
|---|---|---|
| World Bank WDI and API | GDP, poverty, Gini, population, LPI series | data.worldbank.org; api.worldbank.org/v2 |
| World Bank WGI (2025 revision) | Governance | worldbank.org/en/publication/worldwide-governance-indicators |
| World Bank PIP | Poverty at $2.15 (2017 PPP) | pip.worldbank.org |
| World Bank B-READY / Doing Business archive | Business climate | worldbank.org/en/businessready; archive.doingbusiness.org |
| World Bank LPI | Logistics | lpi.worldbank.org |
| UNDP HDR 2026 | HDI and components | hdr.undp.org/data-center/documentation-and-downloads |
| Transparency International | CPI | transparency.org/en/cpi/2025 |
| IMF WEO | Forecasts | imf.org/external/datamapper/api/v1/ |
| Penn World Table 11.0 | Long-run real GDP | rug.nl/ggdc/productivity/pwt (the pwt.sas.upenn.edu link in the guidelines is old) |
| OECD TiVA 2025 | Value added, GVC participation | data-explorer.oecd.org (not stats.oecd.org) |
| UNCTAD-Eora | GVC cross-check | worldmrio.com |
| National Statistics Office of Viet Nam | Latest GDP | nso.gov.vn/en |

## Sections 1, 2, 5 (Anjali): references

- Feenstra, R. C., Inklaar, R., & Timmer, M. P. (2015). The next generation of the Penn World Table. American Economic Review, 105(10), 3150–3182. Data: PWT 11.0. https://www.rug.nl/ggdc/productivity/pwt/
- World Bank. (2026). World Bank country and lending groups (FY2027 classification). https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups
- Johnson, R. C., & Noguera, G. (2012). Accounting for intermediates: Production sharing and trade in value added. Journal of International Economics, 86(2), 224–236.
- National Statistics Office of Viet Nam. (2026, January). Socio-economic situation in the fourth quarter and 2025. https://www.nso.gov.vn/en/data-and-statistics/2026/01/socio-economic-situation-in-the-fourth-quarter-and-2025/
- OECD. (2025). OECD Economic Surveys: Viet Nam 2025. https://www.oecd.org/en/publications/oecd-economic-surveys-viet-nam-2025_fb37254b-en.html
- OECD. (2025). Trade in Value Added (TiVA), 2025 edition. OECD Data Explorer. https://data-explorer.oecd.org/
- Transparency International. (2026). Corruption Perceptions Index 2025. https://www.transparency.org/en/cpi/2025
- UNDP. (2026). Human Development Report 2026 (statistical annex and composite indices time series). https://hdr.undp.org/content/human-development-report-2026 ; data: https://hdr.undp.org/data-center/documentation-and-downloads
- World Bank. (2023). Connecting to Compete 2023 (Logistics Performance Index). https://lpi.worldbank.org/report
- World Bank. (2025). Business Ready 2025 (report and economy data, incl. Viet Nam). https://www.worldbank.org/en/businessready
- World Bank. (2025, June 5). June 2025 update to global poverty lines. https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines
- World Bank. (2025). Worldwide Governance Indicators, 2025 revision. https://www.worldbank.org/en/publication/worldwide-governance-indicators
- World Bank. (n.d.). Poverty and Inequality Platform. https://pip.worldbank.org/
- World Trade Organization. (2026). Trade policy review: Viet Nam, Secretariat report summary (WT/TPR/S/490). https://www.wto.org/english/news_e/news_docs/S490_sum.pdf

## Sections 6, 7, 9 (Will): references

- Dür, A., Baccini, L., & Elsig, M. (2014). The design of international trade agreements: Introducing a new dataset. The Review of International Organizations, 9(3), 353–375. https://doi.org/10.1007/s11558-013-9179-8 (database: https://www.designoftradeagreements.org/)
- Ing, L. Y., Fernandez de Cordoba, S., & Cadot, O. (Eds.). (2016). Non-tariff measures in ASEAN. Economic Research Institute for ASEAN and East Asia & United Nations Conference on Trade and Development. https://unctad.org/en/PublicationsLibrary/ERIA-UNCTAD_Non-Tariff_Measures_in_ASEAN_en.pdf
- International Monetary Fund. (2025). Vietnam: 2025 Article IV consultation—Press release; staff report; and statement by the Executive Director for Vietnam (IMF Country Report No. 25/283). https://www.imf.org/en/publications/cr/issues/2025/10/03/vietnam-2025-article-iv-consultation-press-release-staff-report-and-statement-by-the-570895
- National Statistics Office of Viet Nam. (2026a, January). Press release: Social-economic situation in the fourth quarter and 2025. https://www.nso.gov.vn/en/data-and-statistics/2026/01/press-release-social-economic-situation-in-the-fourth-quarter-and-2025/
- National Statistics Office of Viet Nam. (2026b, January). Socio-economic situation in the fourth quarter and 2025. https://www.nso.gov.vn/en/data-and-statistics/2026/01/socio-economic-situation-in-the-fourth-quarter-and-2025/
- National Statistics Office of Viet Nam. (2026c, September). Statistical summary yearbook of Viet Nam 2025 [Niên giám thống kê tóm tắt 2025]. https://www.nso.gov.vn/wp-content/uploads/2026/09/Nien-giam-thong-ke-Tom-tat-2025.pdf
- Observatory of Economic Complexity. (n.d.). Shrimps and prawns, prepared or preserved in Vietnam trade. https://oec.world/en/profile/bilateral-product/shrimps-and-prawns-prepared-or-preserved/reporter/vnm
- State Bank of Vietnam. (2025). SBV works with BWG on results in 2024 and cooperation plan for 2025. https://sbv.gov.vn/en/w/sbv-works-with-bwg-on-results-in-2024-and-cooperation-plan-for-2025
- United Nations Conference on Trade and Development. (2016). World investment report 2016: Annex tables. https://unctad.org/system/files/official-document/wir2016_AnnexTables_en.pdf
- United Nations Conference on Trade and Development. (2025). World investment report 2025: Country fact sheet – Viet Nam. https://unctad.org/system/files/non-official-document/wir_fs_vn_en.pdf
- United Nations Conference on Trade and Development. (2026). World investment report 2026: Annex tables. https://unctad.org/system/files/official-document/wir2026_annex-tables_en.pdf
- United Nations Conference on Trade and Development. (n.d.-a). International investment agreements navigator: Viet Nam. https://investmentpolicy.unctad.org/international-investment-agreements/countries/229/viet-nam
- United Nations Conference on Trade and Development. (n.d.-b). United Arab Emirates – Viet Nam CEPA (2024) [Treaty entry]. International Investment Agreements Navigator. https://investmentpolicy.unctad.org/international-investment-agreements/treaties/otheriia/5189/united-arab-emirates---viet-nam-cepa-2024-
- United Nations Conference on Trade and Development. (n.d.-c). United Kingdom – Viet Nam FTA (2020) [Treaty entry]. International Investment Agreements Navigator. https://investmentpolicy.unctad.org/international-investment-agreements/treaties/treaties-with-investment-provisions/4950/united-kingdom---viet-nam-fta-2020-
- Vo, T. T., Nguyen, A. D., & Tran, B. M. (2016). Non-tariff measures in Viet Nam. In L. Y. Ing, S. Fernandez de Cordoba, & O. Cadot (Eds.), Non-tariff measures in ASEAN (pp. 155–168). Economic Research Institute for ASEAN and East Asia & United Nations Conference on Trade and Development. https://unctad.org/en/PublicationsLibrary/ERIA-UNCTAD_Non-Tariff_Measures_in_ASEAN_en.pdf
- World Bank. (2026). World development indicators [Data set; GDP in current US$ and FDI net inflows as % of GDP, accessed through World Bank Open Data, DataBank and WITS country profiles]. https://databank.worldbank.org/source/world-development-indicators
- World Bank. (n.d.-a). Frozen shrimps and prawns exports by country, 2019 [World Integrated Trade Solution]. https://wits.worldbank.org/trade/comtrade/en/country/ALL/year/2019/tradeflow/Exports/partner/WLD/product/030613
- World Bank. (n.d.-b). United States frozen shrimps and prawns imports by country, 2023 [World Integrated Trade Solution]. https://wits.worldbank.org/trade/comtrade/en/country/USA/year/2023/tradeflow/Imports/partner/ALL/product/030613
- World Bank. (n.d.-c). United States shrimps and prawns, prepared or preserved imports by country, 2018 [World Integrated Trade Solution]. https://wits.worldbank.org/trade/comtrade/en/country/USA/year/2018/tradeflow/Imports/partner/ALL/product/160520
- World Bank. (n.d.-d). Vietnam non-tariff measures [World Integrated Trade Solution database]. https://wits.worldbank.org/tariff/non-tariff-measures/VNM
- World Bank. (n.d.-e). Vietnam trade summary 2003 [World Integrated Trade Solution]. https://wits.worldbank.org/CountryProfile/en/Country/VNM/Year/2003/Summary
- World Bank. (n.d.-f). Vietnam trade summary 2005 [World Integrated Trade Solution]. https://wits.worldbank.org/CountryProfile/en/Country/VNM/Year/2005/Summarytext
- World Bank. (n.d.-g). Vietnam trade summary 2007 [World Integrated Trade Solution]. https://wits.worldbank.org/CountryProfile/en/Country/VNM/Year/2007/Summarytext
- World Trade Organization. (2021). Trade policy review: Viet Nam – Report by the Secretariat (WT/TPR/S/410). https://www.wto.org/english/tratop_e/tpr_e/s410_e.pdf
- World Trade Organization. (2024). Regional trade agreements facts & figures: Section 1. https://www.wto.org/english/tratop_e/region_e/rtafactfig24s1_e.pdf
- World Trade Organization. (2026a). Trade policy review: Viet Nam – Report by the Secretariat, summary (WT/TPR/S/490). https://www.wto.org/english/news_e/news_docs/S490_sum.pdf
- World Trade Organization. (2026b, November 6). Trade policy review of Viet Nam, 4 and 6 November 2026: Concluding remarks by the Chairperson. https://www.wto.org/english/news_e/news_docs/Viet_Nam_TPR_Concluding_Remarks.pdf
- World Trade Organization. (2026c). Trade policy review: Viet Nam – Report by the Secretariat (WT/TPR/S/490). https://www.wto.org/english/news_e/news_docs/S490.pdf
- World Trade Organization. (n.d.-a). EU – Viet Nam [Regional trade agreements database entry]. https://rtais.wto.org/UI/PublicShowRTAIDCard.aspx?rtaid=872
- World Trade Organization. (n.d.-b). United States — Anti-dumping measures on certain shrimp from Viet Nam (DS404) [Dispute settlement case page]. https://www.wto.org/english/tratop_e/dispu_e/cases_e/ds404_e.htm
- World Trade Organization. (n.d.-c). United States — Anti-dumping measures on certain shrimp from Viet Nam (DS429) [Dispute settlement case page]. https://www.wto.org/english/tratop_e/dispu_e/cases_e/ds429_e.htm
- World Trade Organization. (n.d.-d). Viet Nam [Tariff & Trade Data profile]. https://ttd.wto.org/en/profiles/viet-nam
- World Trade Organization. (n.d.-e). Viet Nam [World tariff profile]. https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/VN_e.pdf
