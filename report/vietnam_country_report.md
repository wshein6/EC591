# Vietnam: Trade and FDI Country Profile
EC 591 Country Team Project · generated 2026-12-09 from the app's data

App link: <add Streamlit Cloud URL>

> **DRAFT:** 44 live series came from saved copies, and 1 parts are waiting for data, so some ranks cover only the economies in the saved copy. Re-run this script where the World Bank/IMF/OECD APIs are reachable before submitting.


## 1. Country Profile

### 1.1 Vietnam at a glance

| Fact | Value |
|---|---|
| Capital | Hanoi |
| Largest city | Ho Chi Minh City |
| Area | 331,338 km² (2024) |
| Population | 101,598,527 (2025) |
| Urban population | 38.8% (2025) |
| Official language | Vietnamese |
| Political system | One-party socialist republic led by the Communist Party of Vietnam |
| Provinces and cities | 34 (since the July 2025 merger, down from 63) |
| Currency | Vietnamese đồng (VND) |
| Income group (World Bank) | Upper middle income |
| GNI per capita, Atlas method | US$4,970 (2025) |

*Source: World Bank WDI (AG.SRF.TOTL.K2, SP.POP.TOTL, SP.URB.TOTL.IN.ZS, NY.GNP.PCAP.CD) and country classifications, live; text facts: WTO Trade Policy Review of Viet Nam 2026, CIA World Factbook, National Assembly Resolution 202/2025/QH15. updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Income group comes live from the World Bank classification (FY2027 classifies Vietnam as upper-middle income from 1 July 2026).*

**Takeaway:** Population 101.6 million (2025). GNI per capita US$4,970 (2025); World Bank income group: Upper middle income.

### Vietnam in Southeast Asia

*Map: Plotly/Natural Earth national boundaries.*

*Note: National outlines only: boundary files still show the old 63 provinces.*

### 1.2 Real income per person rose 9.3× between 1986 and 2023

![1.2 Real income per person rose 9.3× between 1986 and 2023](img/1_country_pr_1_2_real_income_per_person_rose_9_3_between_1986_and_2023.png)

*Source: Penn World Table 11.0 (Feenstra, Inklaar & Timmer), rgdpe / pop, expenditure-side real GDP at chained 2021 PPPs (pwt_gdp_pc.csv).*

*Note: Dotted lines mark the events listed in the team's timeline (WTO Trade Policy Review 2026; World Bank Viet Nam overview).*

**Takeaway:** Real GDP per capita grew about 6.2% a year from 1986 to 2023.

### From farms to factories: agriculture fell from 38% to 12% of GDP

![From farms to factories: agriculture fell from 38% to 12% of GDP](img/1_country_pr_from_farms_to_factories_agriculture_fell_from_38_to_12_of_gd.png)

*Source: World Bank WDI, NV.AGR.TOTL.ZS, NV.IND.TOTL.ZS, NV.IND.MANF.ZS, NV.SRV.TOTL.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Shares need not sum to 100% because taxes less subsidies on products are excluded.*

**Takeaway:** Manufacturing rose from 19% (2005) to 25% of GDP (2025).

### Average real growth by development phase

| Phase | Years | Average real GDP growth, % | Years with data |
|---|---|---|---|
| Đổi Mới to embargo end | 1986–1994 | 6.2 | 9 |
| ASEAN to WTO | 1995–2006 | 7.2 | 12 |
| WTO era | 2007–2019 | 6.5 | 13 |
| COVID and after | 2020–2025 | 5.7 | 6 |

*Source: World Bank WDI, NY.GDP.MKTP.KD.ZG; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Simple average of annual growth rates; WDI growth for Vietnam starts in the mid-1980s, so the first phase may be partly covered.*

**Takeaway:** Growth averaged 6.2% in 1986–1994, 7.2% in 1995–2006, 6.5% in 2007–2019, 5.7% in 2020–2025.

### 1.3 Human Development Index

> **Data pending:** Needs the UNDP HDR 2026 composite indices time series (data/raw/hdr_composite.csv). Run `python pipeline/fetch_hdr.py`, or download it from hdr.undp.org/data-center/documentation-and-downloads.

### Vietnam vs the East Asia & Pacific average

![Vietnam vs the East Asia & Pacific average](img/1_country_pr_vietnam_vs_the_east_asia_pacific_average.png)

*Source: World Bank WDI (SP.DYN.LE00.IN, SE.ADT.LITR.ZS, SE.SEC.ENRR, SE.TER.ENRR) and UNDP HDR 2026; EAP = World Bank EAS aggregate / UNDP East Asia and the Pacific.*

*Note: Each bar shows its latest year; literacy is available only for a few years.*

**Takeaway:** Vietnam is above the regional average on secondary enrolment, but below it on life expectancy (74.7 vs 76.7 years), adult literacy (96% vs 97%) and tertiary enrolment (38% vs 63%).


## 2. Macroeconomic Indicators, Business Climate, Governance and Institutions

### 2.1 GDP: US$515 bn in 2025

**GDP:** 515 bn (2025) · **Global rank:** 71 of 230 · **ASEAN rank:** 4 of 11

![2.1 GDP: US$515 bn in 2025](img/2_macroecono_2_1_gdp_us_515_bn_in_2025.png)

*Source: World Bank WDI, NY.GDP.MKTP.CD; updated 2026-11-11; accessed 2026-12-06; saved copy. Ranks computed by the team.*

**Takeaway:** Vietnam ranks 71 of 230 economies on GDP (2025).

### 2.1 GDP per capita: US$5,066 in 2025

**GDP per capita:** 5,066 (2025) · **Global rank:** 143 of 230 · **ASEAN rank:** 5 of 11

![2.1 GDP per capita: US$5,066 in 2025](img/2_macroecono_2_1_gdp_per_capita_us_5_066_in_2025.png)

*Source: World Bank WDI, NY.GDP.PCAP.CD; updated 2026-11-11; accessed 2026-12-06; saved copy. Ranks computed by the team.*

**Takeaway:** GDP per capita is still below Thailand, Malaysia.

### Real GDP growth averaged 6.3% a year since 2005

![Real GDP growth averaged 6.3% a year since 2005](img/2_macroecono_real_gdp_growth_averaged_6_3_a_year_since_2005.png)

*Source: World Bank WDI, NY.GDP.MKTP.KD.ZG; updated 2026-11-11; accessed 2026-12-06; saved copy; IMF World Economic Outlook, DataMapper NGDP_RPCH, accessed 2026-12-06; saved copy*

*Note: Hatched bars are IMF figures for years without WDI data. Latest official estimate from the National Statistics Office: 2025 GDP about US$514 bn, growth 8.02%, GDP per capita US$5,026.*

**Takeaway:** Average real growth 6.3% a year over 2005–2025; 2025: 8.0%. IMF projects 8.4% for 2026.

### 2.2 Extreme poverty fell from 44% (1992) to 1.0% (2022)

![2.2 Extreme poverty fell from 44% (1992) to 1.0% (2022)](img/2_macroecono_2_2_extreme_poverty_fell_from_44_1992_to_1_0_2022.png)

*Source: World Bank Poverty and Inequality Platform API (povline=2.15, ppp_version=2017).*

*Note: Survey years only, no interpolation. In June 2025 the World Bank replaced the $2.15 line with $3.00 a day (2021 PPP); $2.15 is shown because the guidelines ask for it (switch above). Vietnamese surveys before and after 2010 are not fully comparable.*

**Takeaway:** Share below $2.15/day: 44.4% in 1992 → 1.0% in 2022.

### Gini index: 36.1 in 2022

![Gini index: 36.1 in 2022](img/2_macroecono_gini_index_36_1_in_2022.png)

*Source: World Bank WDI, SI.POV.GINI; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Survey years only.*

**Takeaway:** Vietnam's Gini is 36.1 (2022): moderate inequality.

### 2.3 B-READY 2025: Vietnam's pillar scores and ranks

![2.3 B-READY 2025: Vietnam's pillar scores and ranks](img/2_macroecono_2_3_b_ready_2025_vietnam_s_pillar_scores_and_ranks.png)

| Pillar | Vietnam score | Rank | ASEAN rank |
|---|---|---|---|
| Operational Efficiency | 70.44 | 16 of 101 | 2 of 11 (no data: Brunei, Myanmar, Thailand) |
| Public Services | 53.93 | 58 of 101 | 5 of 11 (no data: Brunei, Myanmar, Thailand) |
| Regulatory Framework | 67.03 | 55 of 101 | 3 of 11 (no data: Brunei, Myanmar, Thailand) |

*Source: World Bank Business Ready 2025 (101 economies), pillar and topic scores workbook; ranks computed by the team.*

*Note: Not covered by B-READY 2025: Thailand. Doing Business (legacy) was discontinued in 2021 and its series has been withdrawn from World Bank data, so this section uses B-READY 2025.*

**Takeaway:** Weakest topics: Business Insolvency (35.7), Market Competition (47.6); strongest: Financial Services (80.3), Utility Services (90.0).

### Vietnam's weakest B-READY topics: Business Insolvency and Market Competition

![Vietnam's weakest B-READY topics: Business Insolvency and Market Competition](img/2_macroecono_vietnam_s_weakest_b_ready_topics_business_insolvency_and_mar.png)

*Source: World Bank Business Ready 2025; topic ranks among 101 economies computed by the team.*

*Note: Red bars score below 50.*

**Takeaway:** Business Insolvency scores 35.7 (rank 72 of 101) and Market Competition 47.6 (rank 59 of 101).

### 2.4 Governance: strongest on Political Stability, weakest on Voice & Accountability

![2.4 Governance: strongest on Political Stability, weakest on Voice & Accountability](img/2_macroecono_2_4_governance_strongest_on_political_stability_weakest_on_v.png)

| Dimension | Score (0–100) | Year | Global rank | ASEAN rank | Change over 10 years |
|---|---|---|---|---|---|
| Voice & Accountability | 34.5 | 2025 | 168 of 203 | 8 of 11 | -1.9 |
| Political Stability | 67.7 | 2025 | 106 of 207 | 7 of 11 | 1.2 |
| Government Effectiveness | 56.0 | 2025 | 93 of 205 | 7 of 11 | 1.6 |
| Regulatory Quality | 53.1 | 2025 | 106 of 205 | 7 of 11 | 3.1 |
| Rule of Law | 55.7 | 2025 | 110 of 207 | 5 of 11 | 2.5 |
| Control of Corruption | 45.9 | 2025 | 96 of 207 | 4 of 11 | 5.4 |

*Source: World Bank Worldwide Governance Indicators, 2025 revision (scores 0–100), World Bank API GOV_WGI_*.SC; ranks computed by the team. updated 2026-09-25; accessed 2026-12-06; saved copy*

*Note: The 2025 revision changed the method and no longer publishes percentile ranks; the old WGI site is retired, so only the new data are used. ASEAN average = simple mean of members with data.*

**Takeaway:** Political Stability scores 67.7 (rank 106 of 207); Voice & Accountability scores 34.5 (rank 168 of 203).

### 2.5 Vietnam's CPI score rose from 31 (2012) to 41 (2025)

**CPI score:** 41 (2025) · **Global rank (computed):** 81 of 182 · **ASEAN rank:** 5 of 11

![2.5 Vietnam's CPI score rose from 31 (2012) to 41 (2025)](img/2_macroecono_2_5_vietnam_s_cpi_score_rose_from_31_2012_to_41_2025.png)

*Source: Transparency International, Corruption Perceptions Index 2025 (full results incl. 2012–2025).*

*Note: Scores before 2012 use a different scale, so the chart starts in 2012.*

**Takeaway:** Vietnam ranks 81 of 182 and 5 of 11 in ASEAN (2025).

### ASEAN members, CPI 2025

![ASEAN members, CPI 2025](img/2_macroecono_asean_members_cpi_2025.png)

*Source: Transparency International CPI 2025.*

### 2.6 LPI 2023: Vietnam scores 3.3, rank 49 of 182

**LPI overall:** 3.30 (2023) · **Global rank (computed):** 49 of 182 · **ASEAN rank:** 4 of 11 (no data: Brunei, Myanmar, Timor-Leste)

![2.6 LPI 2023: Vietnam scores 3.3, rank 49 of 182](img/2_macroecono_2_6_lpi_2023_vietnam_scores_3_3_rank_49_of_182.png)

*Source: World Bank WDI, LP.LPI.OVRL.XQ and components (CUST, INFR, ITRN, LOGS, TRAC, TIME); updated 2026-11-11; accessed 2026-12-06; saved copy*

**Takeaway:** Best component: Tracking & tracing (3.4); weakest: Customs (3.1).

### LPI overall score by edition, 2007–2023

![LPI overall score by edition, 2007–2023](img/2_macroecono_lpi_overall_score_by_edition_2007_2023.png)

*Source: World Bank WDI, LP.LPI.OVRL.XQ; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: LPI editions: 2007, 2010, 2012, 2014, 2016, 2018, 2023. WDI stores the 2023 edition under the year 2022; it is labelled 2023 here.*

### LPI 2.0 (2024 data): Vietnam is strongest on maritime connectivity, weakest on B2B postal delivery time

![LPI 2.0 (2024 data): Vietnam is strongest on maritime connectivity, weakest on B2B postal delivery time](img/2_macroecono_lpi_2_0_2024_data_vietnam_is_strongest_on_maritime_connectiv.png)

| Indicator | Unit | Year | Vietnam | Thailand | Malaysia | Indonesia | Vietnam: global rank | Vietnam: ASEAN rank |
|---|---|---|---|---|---|---|---|---|
| Air cargo import dwell time | days (median) | 2024 | 1.7 | 1.2 | 0.4 | 1.1 | 79 of 131 | 7 of 11 (no data: Brunei, Lao PDR, Timor-Leste) |
| Aviation connectivity | partner economies | 2024 | 108.0 | 122.5 | 116.5 | 107.0 | 43 of 131 | 4 of 11 (no data: Brunei, Lao PDR, Timor-Leste) |
| Container import dwell time at port | days (median) | 2024 | 3.6 | 2.9 | 3.5 | 2.0 | 60 of 164 | 8 of 11 (no data: Lao PDR) |
| Maritime connectivity | partner economies | 2024 | 48.0 | 38.0 | 74.0 | 28.0 | 26 of 173 | 3 of 11 (no data: Lao PDR) |
| Postal connectivity (B2B) | partner economies | 2024 | 83.0 | 101.5 | 110.5 | 98.5 | 53 of 197 | 5 of 11 |
| B2B postal delivery time | days (median) | 2024 | 4.5 | 1.8 | 1.3 | 5.7 | 128 of 194 | 9 of 11 |

*Source: World Bank Logistics Performance Indicators (LPI) 2.0, Data360 dataset WB_LPI_20; lpi2.csv.*

*Note: LPI 2.0 uses measured data (shipping schedules, port and airport dwell times, postal tracking) and has no overall score or overall ranking, so the doc's 'LPI 2.0 rank' is shown per core indicator. Time measures are medians; for those, lower is better. Kept separate from the 1–5 LPI scores because the method differs.*

**Takeaway:** Vietnam ranks 26 of 173 on maritime connectivity but 128 of 194 on B2B postal delivery time.

### 2.7 Scorecard: Vietnam's rankings and what they mean for trade and FDI

| Index | Value | Global rank (computed) | Published rank | ASEAN rank | Implication for trade and investment |
|---|---|---|---|---|---|
| HDI |  | n/a | 96 / 193 | n/a | Educated, healthy workforce for its income level |
| B-READY: operational efficiency (2025) | 70.44 | 16 / 101 | 16 / 101 | 2 of 11 | Easy to set up and run export plants |
| WGI: Rule of Law (2025) | 55.75 | 110 / 207 |  | 5 of 11 | Weak contract enforcement for local suppliers |
| WGI: Political Stability (2025) | 67.66 | 106 / 207 |  | 7 of 11 | Predictable environment for long-term FDI |
| CPI (2025) | 41.0 | 81 / 182 | 81 / 182 | 5 of 11 | Informal costs, licensing risk |
| LPI (2023) | 3.3 | 49 / 182 | 43 / 139 | 4 of 11 | Good port connections for exporting |

*Ranks computed by the team from each source's latest data (global = economies with data; ASEAN = out of all 11 members, with members lacking data named). Published ranks: UNDP HDR 2026, B-READY 2025, TI CPI 2025, LPI 2023.*

*Note: ASEAN ranks are out of 11 and exclude members with no data: B-READY – Brunei, Myanmar, Thailand; LPI – Brunei, Myanmar, Timor-Leste. Where computed and published ranks differ, the Data checks page lists the difference (usually ties or economies missing from one release).*

**Takeaway:** Vietnam's institutions rank lower than its human capital and logistics: stability and fast administration attract export FDI, while legal protection and corruption remain the weak points.


## 3. Openness & Trade Patterns

### 3.1 Vietnam trades 190% of its GDP, ranking 7 of 167 economies

**Vietnam openness:** 190.3% (2025) · **Change since 2003:** +66.0 pp · **Global rank:** 7 of 167 · **ASEAN rank:** 2 of 11 (no data: Lao PDR, Myanmar, Timor-Leste)

![3.1 Vietnam trades 190% of its GDP, ranking 7 of 167 economies](img/3_openness_t_3_1_vietnam_trades_190_of_its_gdp_ranking_7_of_167_economies.png)

*Source: World Bank WDI, NE.TRD.GNFS.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy. Ranking computed by the team.*

*Note: Openness = (exports + imports of goods and services) / GDP. Ratios above 100% are common for processing-trade economies because gross trade counts imported inputs twice. Ranks use all economies with data in 2025.*

**Takeaway:** Vietnam's trade was 190% of GDP in 2025, up from 124% in 2003, higher than Thailand, Malaysia, Indonesia and the East Asia & Pacific average (64%).

### Add-on: Vietnam is far more open than its population size predicts

![Add-on: Vietnam is far more open than its population size predicts](img/3_openness_t_add_on_vietnam_is_far_more_open_than_its_population_size_pre.png)

*Source: World Bank WDI, NE.TRD.GNFS.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy; World Bank WDI, SP.POP.TOTL; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: 2025, 167 economies. Large countries trade less relative to GDP, so openness is compared with the fitted line.*

**Takeaway:** Vietnam sits 3.1× above the openness predicted for its population.

### 3.2 Goods surplus of US$42 bn in 2025; services deficit

![3.2 Goods surplus of US$42 bn in 2025; services deficit](img/3_openness_t_3_2_goods_surplus_of_us_42_bn_in_2025_services_deficit.png)

*Source: World Bank WDI, BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, NY.GDP.MKTP.CD; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Balance-of-payments basis (IMF BPM6), not customs data, so values differ from GSO/customs totals.*

**Takeaway:** Vietnam ran a goods surplus of US$41.9 bn in 2025 (surplus in 10 of the last 10 years) and a services deficit of US$10.2 bn in 2025.

### Add-on: Biggest surplus with United States, biggest deficit with China (2023)

![Add-on: Biggest surplus with United States, biggest deficit with China (2023)](img/3_openness_t_add_on_biggest_surplus_with_united_states_biggest_deficit_wi.png)

*Source: WITS (UN Comtrade-based), partner_trade_vnm.csv (Vietnam-reported goods trade).*

*Note: Top 12 partners by total goods trade. Red = Vietnam surplus, navy = deficit.*

**Takeaway:** Largest surplus: United States (US$83.2 bn); largest deficit: China (US$50.1 bn).

### 3.3 Machinery and electronics dominate Vietnam's exports (2023)

![3.3 Machinery and electronics dominate Vietnam's exports (2023)](img/3_openness_t_3_3_machinery_and_electronics_dominate_vietnam_s_exports_202.png)

*Source: WITS (UN Comtrade-based) product groups (HS sections), product_shares_vnm.csv.*

*Note: Shares computed over the 16 HS-section groups. Same groups for exports and imports, so the overlap in machinery/electronics reflects processing trade.*

**Takeaway:** Top three: Mach and Elec 47%; Textiles and Clothing 11%; Miscellaneous 8%.

### Add-on: Exports structure, 2013 vs 2023

![Add-on: Exports structure, 2013 vs 2023](img/3_openness_t_add_on_exports_structure_2013_vs_2023.png)

*Source: WITS (UN Comtrade-based), product_shares_vnm.csv.*

**Takeaway:** Machinery & electronics went from 31% to 47% of exports.

### 3.4 United States is Vietnam's largest export market (2023)

![3.4 United States is Vietnam's largest export market (2023)](img/3_openness_t_3_4_united_states_is_vietnam_s_largest_export_market_2023.png)

*Source: WITS (UN Comtrade-based) bilateral goods trade, top15_exports_2023.csv.*

*Note: 2023; share of Vietnam's total goods exports to/from all partners.*

**Takeaway:** United States takes 27.1% of Vietnam's exports (US$97 bn); the top 3 together take 51%.

### 3.4 China is Vietnam's largest import source (2023)

![3.4 China is Vietnam's largest import source (2023)](img/3_openness_t_3_4_china_is_vietnam_s_largest_import_source_2023.png)

*Source: WITS (UN Comtrade-based) bilateral goods trade, top15_imports_2023.csv.*

*Note: 2023; share of Vietnam's total goods imports to/from all partners.*

**Takeaway:** China takes 35.3% of Vietnam's imports (US$111 bn); the top 3 together take 59%.

### Add-on: The US share of Vietnam's exports keeps rising

![Add-on: The US share of Vietnam's exports keeps rising](img/3_openness_t_add_on_the_us_share_of_vietnam_s_exports_keeps_rising.png)

*Source: WITS (UN Comtrade-based), partner_trade_vnm.csv.*

*Note: Years available in the file only; lines connect available years.*

**Takeaway:** US share: 19% in 2005 → 27% in 2023.

### 3.5 Exports: United States alone takes 27% (2023)

**Top partner:** United States (2023) · **Top-1 share:** 27.1% · **HHI:** 1,172 · **Effective no. of partners:** 8.5

![3.5 Exports: United States alone takes 27% (2023)](img/3_openness_t_3_5_exports_united_states_alone_takes_27_2023.png)

*Source: WITS (UN Comtrade-based), partner_trade_vnm.csv; HHI computed by the team.*

*Note: HHI = Σ(partner share²), shown ×10,000; above 1,500 is 'moderately concentrated' by the US DOJ convention. Effective number of partners = 1/HHI.*

**Takeaway:** The exports HHI moved from 833 in 2005 to 1,172 in 2023; the effective number of partners fell from 12.0 to 8.5.

### 3.5 Imports: China alone takes 35% (2023)

**Top partner:** China (2023) · **Top-1 share:** 35.3% · **HHI:** 1,660 · **Effective no. of partners:** 6.0

![3.5 Imports: China alone takes 35% (2023)](img/3_openness_t_3_5_imports_china_alone_takes_35_2023.png)

*Source: WITS (UN Comtrade-based), partner_trade_vnm.csv; HHI computed by the team.*

*Note: HHI = Σ(partner share²), shown ×10,000; above 1,500 is 'moderately concentrated' by the US DOJ convention. Effective number of partners = 1/HHI.*

**Takeaway:** The imports HHI moved from 896 in 2005 to 1,660 in 2023; the effective number of partners fell from 11.2 to 6.0.

### 3.6 Manufactures went from 53% to 85% of merchandise exports (2003–2023)

![3.6 Manufactures went from 53% to 85% of merchandise exports (2003–2023)](img/3_openness_t_3_6_manufactures_went_from_53_to_85_of_merchandise_exports_2.png)

*Source: World Bank WDI, TX.VAL.MANF.ZS.UN, TX.VAL.FOOD.ZS.UN, TX.VAL.FUEL.ZS.UN, TX.VAL.TECH.MF.ZS, BX.GSR.NFSV.CD, BX.GSR.MRCH.CD; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: 'High-tech' is a product label (share of manufactured exports): it may reflect assembly of imported components, not domestic technology content. Services share uses BoP values.*

**Takeaway:** Vietnam: manufactures 53% → 85% (2003–2023); food 23% → 9% (2003–2023); fuels 21% → 1% (2003–2023); high-tech 9% → 44% (2008–2023); services 14% → 6%.

### 3.7 Exports rise with partner GDP (slope 0.62)

![3.7 Exports rise with partner GDP (slope 0.62)](img/3_openness_t_3_7_exports_rise_with_partner_gdp_slope_0_62.png)

*Source: WITS (UN Comtrade-based) bilateral exports; partner GDP from World Bank WDI NY.GDP.MKTP.CD (file value where WDI missing); distances from gravity_panel_vnm.csv (approximate, capital-to-capital).*

*Note: Illustrative bivariate fit on 42 partners, 2023 — not the Lab I PPML structural gravity.*

**Takeaway:** A 1% larger partner GDP goes with 0.62% higher Vietnamese exports.

### 3.7 Exports fall with partner distance (slope -0.18)

![3.7 Exports fall with partner distance (slope -0.18)](img/3_openness_t_3_7_exports_fall_with_partner_distance_slope_0_18.png)

*Source: WITS (UN Comtrade-based) bilateral exports; partner GDP from World Bank WDI NY.GDP.MKTP.CD (file value where WDI missing); distances from gravity_panel_vnm.csv (approximate, capital-to-capital).*

*Note: Illustrative bivariate fit on 24 partners, 2023 — not the Lab I PPML structural gravity.*

**Takeaway:** A 1% longer distance goes with 0.18% lower exports. The US sits 17× above the distance line.


## 4. Trade Specialization & Comparative Advantage

### 4.1 Vietnam's strongest RCAs are in Footwear, Textiles and Clothing, Hides and Skins (2023)

![4.1 Vietnam's strongest RCAs are in Footwear, Textiles and Clothing, Hides and Skins (2023)](img/4_trade_spec_4_1_vietnam_s_strongest_rcas_are_in_footwear_textiles_and_cl.png)

*Source: WITS (UN Comtrade-based) revealed comparative advantage, rca_sectors_heatmap.csv.*

*Note: Balassa RCA = (sector's share of the country's exports) / (sector's share of world exports). RCA > 1 means the country's export share in that sector exceeds the world's. Colour on a log scale centred at RCA = 1.*

**Takeaway:** Top sectors by peer — Thailand: Plastic or Rubber (2.3), Food Products (2.0); Malaysia: Fuels (1.8), Mach and Elec (1.7); Indonesia: Footwear (4.4), Vegetable (3.7); China: Footwear (2.2), Textiles and Clothing (2.0).

### Vietnam has RCA > 1 in 6 of 16 sectors (2023)

![Vietnam has RCA > 1 in 6 of 16 sectors (2023)](img/4_trade_spec_vietnam_has_rca_1_in_6_of_16_sectors_2023.png)

*Source: WITS (UN Comtrade-based) revealed comparative advantage, rca_sectors_heatmap.csv.*

*Note: Balassa RCA = (sector's share of the country's exports) / (sector's share of world exports). RCA > 1 means the country's export share in that sector exceeds the world's. Log axis.*

**Takeaway:** Footwear RCA is 9.0; machinery & electronics 2.00.

### 4.2 Comparative advantage shifted toward Miscellaneous, Mach and Elec, Metals (2013→2022)

![4.2 Comparative advantage shifted toward Miscellaneous, Mach and Elec, Metals (2013→2022)](img/4_trade_spec_4_2_comparative_advantage_shifted_toward_miscellaneous_mach_.png)

*Source: WITS RCA, rca_dynamics_vnm_2013_2022.csv.*

*Note: Above the 45° line = RCA rose. Gained/lost = change larger than ±0.1 (team threshold).*

**Takeaway:** Gained: Miscellaneous, Mach and Elec, Metals. Lost most: Footwear, Vegetable, Textiles and Clothing, Animal. Hides and Skins, Textiles and Clothing, Footwear still have RCA > 1 despite falling.

### Sectors sorted by RCA change

**Sectors with RCA > 1, 2013:** 6 · **Sectors with RCA > 1, 2022:** 5

| product_name | rca_2013 | rca_2022 | delta | direction |
|---|---|---|---|---|
| Miscellaneous | 0.75 | 1.19 | 0.44 | gained |
| Mach and Elec | 1.54 | 1.95 | 0.41 | gained |
| Metals | 0.44 | 0.62 | 0.18 | gained |
| Wood | 0.94 | 0.99 | 0.05 | stable |
| Transportation | 0.13 | 0.18 | 0.05 | stable |
| Plastic or Rubber | 0.77 | 0.79 | 0.02 | stable |
| Chemicals | 0.16 | 0.17 | 0.01 | stable |
| Food Products | 0.63 | 0.6 | -0.03 | stable |
| Stone and Glass | 0.31 | 0.2 | -0.11 | stable |
| Fuels | 0.34 | 0.05 | -0.29 | lost |
| Hides and Skins | 3.0 | 2.63 | -0.37 | lost |
| Minerals | 0.8 | 0.32 | -0.48 | lost |
| Animal | 1.7 | 0.91 | -0.79 | lost |
| Textiles and Clothing | 4.24 | 3.4 | -0.84 | lost |
| Vegetable | 1.97 | 0.87 | -1.1 | lost |
| Footwear | 11.19 | 9.21 | -1.98 | lost |

*Source: WITS RCA, rca_dynamics_vnm_2013_2022.csv.*

**Takeaway:** Vietnam had RCA > 1 in 6 sectors in 2013 and 5 in 2022: specialization narrowed. Machinery and electronics RCA rose from 1.54 to 1.95, while the Animal and Vegetable groups dropped below 1, so the narrowing reflects a move out of farm and resource goods, not lost manufacturing strength.

### 4.3 Vietnam has 9% of US capital per worker (2019)

![4.3 Vietnam has 9% of US capital per worker (2019)](img/4_trade_spec_4_3_vietnam_has_9_of_us_capital_per_worker_2019.png)

*Source: Penn World Table (rnna / emp), endowments_pwt.csv; ratio to US computed by the team.*

*Note: Capital stock at constant 2017 national prices (rnna) divided by persons engaged (emp).*

**Takeaway:** Vietnam's K/L ratio is 9% of the US level — the lowest of the group: labor-abundant.

### Resource rents fell from 14% of GDP (2008) to 2.5% (2021)

![Resource rents fell from 14% of GDP (2008) to 2.5% (2021)](img/4_trade_spec_resource_rents_fell_from_14_of_gdp_2008_to_2_5_2021.png)

*Source: World Bank WDI, NY.GDP.TOTL.RT.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: Each economy's last non-missing year is used for the ASEAN rank. WDI rents series end earlier than most indicators.*

**Takeaway:** Vietnam ranks 7 of 11 in ASEAN on resource rents (2.5% of GDP, 2021).

### Endowment scorecard, 2019

| Economy | K/L, % of US | Human capital index (PWT) | Resource rents, % GDP | GDP per capita, US$ | Arable land, ha per person | Investment, % GDP |
|---|---|---|---|---|---|---|
| Bangladesh | 9.56 | 2.1 | 0.64 | 2129.8 | 0.05 | 32.21 |
| China | 28.58 | 2.7 | 1.27 | 10342.9 | 0.08 | 42.25 |
| Indonesia | 30.35 | 2.29 | 3.24 | 4106.95 | 0.07 | 32.35 |
|  | 78.35 | 3.59 |  |  |  |  |
|  | 91.29 | 3.77 |  |  |  |  |
| Malaysia | 49.8 | 3.08 | 6.2 | 10920.19 | 0.03 | 22.94 |
| Philippines | 14.21 | 2.71 | 0.79 | 3400.79 | 0.05 | 27.16 |
| Thailand | 27.55 | 2.8 | 1.51 | 7605.7 | 0.23 | 22.57 |
|  | 100.0 | 3.75 |  |  |  |  |
| Viet Nam | 8.94 | 2.87 | 2.5 | 3440.9 | 0.07 | 30.36 |

*Source: Penn World Table and World Bank WDI, endowments_merged_2019.csv.*

### 4.4 Vietnam imports intermediates and exports finished goods (2023)

![4.4 Vietnam imports intermediates and exports finished goods (2023)](img/4_trade_spec_4_4_vietnam_imports_intermediates_and_exports_finished_goods.png)

*Source: WITS (UN Comtrade-based), ho_style_product_shares_vnm.csv; shares recomputed over total HS-section trade.*

*Note: Electronics exports can look 'high-tech', while the task done in Vietnam is labor-intensive assembly with imported parts.*

### RCA in labor-, capital- and resource-intensive sectors

| product_name | CHN | IDN | MYS | PHL | THA | VNM |
|---|---|---|---|---|---|---|
| Chemicals | 0.7 | 0.41 | 0.36 | 0.16 | 0.4 | 0.15 |
| Footwear | 2.25 | 4.4 | 0.05 | 0.44 | 0.33 | 9.01 |
| Fuels | 0.1 | 1.62 | 1.79 | 0.09 | 0.18 | 0.05 |
| Mach and Elec | 1.93 | 0.37 | 1.67 | 2.48 | 1.5 | 2.0 |
| Minerals | 0.09 | 1.75 | 0.22 | 1.48 | 0.15 | 0.29 |
| Textiles and Clothing | 1.98 | 1.39 | 0.19 | 0.46 | 0.63 | 3.24 |

*Source: WITS (UN Comtrade-based) revealed comparative advantage, rca_sectors_heatmap.csv.*

### Verdict: does comparative advantage match Heckscher–Ohlin?

Vietnam is labor-abundant (low K/L, see 4.3) and its highest RCAs are in labor-intensive footwear (9.01) and textiles & clothing (3.24): **H–O broadly holds** for these sectors.

Machinery & electronics also has RCA 2.0, which looks capital/skill-intensive, but intermediate goods are 27% of imports vs 13% of exports — Vietnam imports components and does the labor-intensive assembly stage, so this is consistent with H–O applied to tasks, not products.

Fuels RCA is only 0.05: Vietnam no longer specializes in resources, unlike Indonesia (1.62).

### 4.5 How do exporters look? (optional)

Not included in this version — awaiting GSO/Enterprise Survey series. Section 6 reports that foreign-invested firms supplied 78% of goods exports in 2025 (NSO).


## 5. Position in Global Value Chains

### 5.1 Foreign content is 46.1% of Vietnam's gross exports (2024)

![5.1 Foreign content is 46.1% of Vietnam's gross exports (2024)](img/5_position_i_5_1_foreign_content_is_46_1_of_vietnam_s_gross_exports_2024.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

*Note: Use TiVA for every chart. The lecture slide (57.1% VAX in 2020) used the older 2023 edition; the 2026 edition gives 54.6% for 2020.*

**Takeaway:** Foreign content rose from 40.1% in 2015 to 46.1% in 2024: almost half of each export dollar is imported content.

### Foreign-content share: Vietnam vs peers, China and the world

**Rank among TiVA economies (highest foreign share = 1):** 6 of 83 · **ASEAN rank:** 2 of 11 (no data: Timor-Leste)

![Foreign-content share: Vietnam vs peers, China and the world](img/5_position_i_foreign_content_share_vietnam_vs_peers_china_and_the_world.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

### Value-added share of exports (VAX ratio) — update of the lecture table

| iso3 | 2005 | 2010 | 2015 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|
| China | 76.3 | 80.6 | 83.9 | 84.3 | 83.4 | 83.4 |
| Japan | 89.8 | 87.5 | 84.8 | 86.1 | 79.5 | 81.0 |
| United States | 90.2 | 90.0 | 91.7 | 93.0 | 91.9 | 93.5 |
| Vietnam | 67.9 | 67.0 | 59.9 | 54.6 | 51.5 | 53.9 |
| World | 79.0 | 78.1 | 78.5 | 78.1 | 76.1 | 77.4 |

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv. VAX = EXGR_DVA / EXGR.*

*Note: Lecture slide (different database): Vietnam 62.6% in 2004 and 57.1% in 2020; world 79.2%.*

### 5.2 Vietnam's GVC participation is 57.9% of exports, almost all backward (2024)

![5.2 Vietnam's GVC participation is 57.9% of exports, almost all backward (2024)](img/5_position_i_5_2_vietnam_s_gvc_participation_is_57_9_of_exports_almost_al.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

*Note: Participation = backward + forward. High participation measures integration, not how much value Vietnam keeps.*

**Takeaway:** Participation rose from 52.3% (2015) to 57.9% (2024); backward 46.1%, forward 11.8%.

### Vietnam's backward and forward participation over time

![Vietnam's backward and forward participation over time](img/5_position_i_vietnam_s_backward_and_forward_participation_over_time.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

### 5.3 Vietnam is downstream: position index -0.27

![5.3 Vietnam is downstream: position index -0.27](img/5_position_i_5_3_vietnam_is_downstream_position_index_0_27.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

*Note: Below the 45° line = downstream (more foreign inputs than own inputs sold to others). Position index = ln(1 + forward) − ln(1 + backward); negative means downstream.*

**Takeaway:** Vietnam is the 4th most downstream of 83 TiVA economies.

### Vietnam imports intermediates and exports consumer and capital goods

![Vietnam imports intermediates and exports consumer and capital goods](img/5_position_i_vietnam_imports_intermediates_and_exports_consumer_and_capit.png)

*Source: WITS (UN Comtrade-based), UNCTAD stage-of-processing groups, product_shares_vnm.csv.*

*Note: Shares computed over the four end-use groups.*

**Takeaway:** Intermediates are 27% of imports but 13% of exports; consumer + capital goods are 80% of exports.

### 5.4 Electrical equipment is Vietnam's most GVC-integrated industry (2024)

![5.4 Electrical equipment is Vietnam's most GVC-integrated industry (2024)](img/5_position_i_5_4_electrical_equipment_is_vietnam_s_most_gvc_integrated_in.png)

*Source: OECD Trade in Value Added (TiVA) 2026 edition, OECD Data Explorer (EXGR_FVA, EXGR_FVASH, FEXGR_DVA share); gross exports and domestic VA derived as FVA / FVASH and EXGR − FVA; tiva.csv.*

*Note: TiVA industries are broad (all electronics in one industry). Industries with less than 1% of Vietnam's gross exports are left out. Foreign-owned firms produce about 73% of exports (OECD Economic Survey of Viet Nam 2025).*

**Takeaway:** Highest foreign content: Electrical equipment 55.1%, Motor vehicles 54.8%, Chemicals 54.4%. Electronics (computers, electronic and optical products) is close behind at 53.6%, but it is by far the largest export industry (34% of gross exports), so it carries the largest share of Vietnam's foreign value added in dollar terms.


## 6. Foreign Direct Investment

### Overview

FDI inflows have run at roughly 4–5% of GDP every year since 2010 and reached US$20.35 billion in 2025 (UNCTAD, 2026; World Bank, 2026). The inward stock was US$269.5 billion in 2025, about half of GDP, while Vietnam's own outward stock was only US$14.3 billion (UNCTAD, 2026).

**FDI inflows, 2025:** US$20.35 bn · **Inward FDI stock, 2025:** US$269.5 bn · **Outward FDI stock, 2025:** US$14.3 bn

*Source: UNCTAD World Investment Report 2026 annex tables; World Bank WDI.*

### 6.1 FDI inflows have held at about 4–5% of GDP since 2010

**Latest:** 4.3% of GDP (2025) · **Average since 2010:** 4.5% · **Global rank:** 48 of 228 · **ASEAN rank:** 6 of 11

![6.1 FDI inflows have held at about 4–5% of GDP since 2010](img/6_foreign_di_6_1_fdi_inflows_have_held_at_about_4_5_of_gdp_since_2010.png)

*Source: World Bank WDI, BX.KLT.DINV.WD.GD.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy. Will's original series: UNCTAD (2016, 2026) inflows divided by World Bank (2026) GDP.*

*Note: Series starts in 2010 because the World Bank's GDP series for Vietnam breaks between 2009 and 2010 after the GDP revision. Toggle peers in the sidebar.*

**Takeaway:** Inflows stayed within a narrow band, peaking in 2010 and dipping only in 2014, so the 2025 US tariff shock has not yet shown up in the ratio.

### 6.2 East Asian investors dominate: South Korea 17.9%, Singapore 17.0%, Japan 15.0%

Of the US$529.6 billion of registered FDI capital in projects still valid at the end of 2025, South Korea, Singapore and Japan lead.

![6.2 East Asian investors dominate: South Korea 17.9%, Singapore 17.0%, Japan 15.0%](img/6_foreign_di_6_2_east_asian_investors_dominate_south_korea_17_9_singapore.png)

| Source | Projects | Registered capital (US$ bn) | Share, % | Citation |
|---|---|---|---|---|
| South Korea | 10379 | 94.6 | 17.9 | NSO (2026c) |
| Singapore | 4400 | 89.9 | 17.0 | NSO (2026c) |
| Japan | 5717 | 79.3 | 15.0 | NSO (2026c) |
| Taiwan | 3413 | 42.3 | 8.0 | NSO (2026c) |
| Hong Kong, China | 3226 | 41.4 | 7.8 | NSO (2026c) |
| China | 6318 | 35.0 | 6.6 | NSO (2026c) |

*Source: National Statistics Office of Viet Nam (2026c), Statistical summary yearbook 2025; registered capital of valid projects at end-2025.*

**Takeaway:** Recent flows: Singapore was the largest source over 2020–2025 with 29.7% of the total, followed by China and Hong Kong, China (WTO, 2026c). In 2025 alone, Singapore registered US$9.4 bn and China US$5.7 bn (NSO, 2026c).

### 6.3 Manufacturing holds 61.5% of registered FDI capital, far ahead of real estate (15.0%)

![6.3 Manufacturing holds 61.5% of registered FDI capital, far ahead of real estate (15.0%)](img/6_foreign_di_6_3_manufacturing_holds_61_5_of_registered_fdi_capital_far_a.png)

| Sector | Projects | Registered capital (US$ bn) | Share, % | Citation |
|---|---|---|---|---|
| Manufacturing | 19068 | 325.9 | 61.5 | NSO (2026c) |
| Real estate | 1318 | 79.6 | 15.0 | NSO (2026c) |
| Electricity, gas and steam | 205 | 42.6 | 8.1 | NSO (2026c) |
| Wholesale and retail trade | 9304 | 12.8 | 2.4 | NSO (2026c) |
| Construction | 1883 | 10.7 | 2.0 | NSO (2026c) |
| Professional, scientific and technical | 5166 | 6.5 | 1.2 | NSO (2026c) |
| Information and communication | 3269 | 5.2 | 1.0 | NSO (2026c) |

*Source: National Statistics Office of Viet Nam (2026c), Statistical summary yearbook 2025; registered capital of valid projects at end-2025.*

**Takeaway:** New flows tilt the same way: manufacturing took 68% of newly registered FDI capital in 2024 and real estate 19% (WTO, 2026c).

### 6.4 Greenfield and expansion dominate: only 18.3% came through share purchases

![6.4 Greenfield and expansion dominate: only 18.3% came through share purchases](img/6_foreign_di_6_4_greenfield_and_expansion_dominate_only_18_3_came_through.png)

| Component, 2025 | US$ bn | Share, % | Citation |
|---|---|---|---|
| Newly registered projects | 17.32 | 45.1 | NSO (2026a) |
| Additional capital for existing projects | 14.07 | 36.6 | NSO (2026a) |
| Capital contributions and share purchases | 7.03 | 18.3 | NSO (2026a) |
| of which: share purchases with no new charter capital | 4.48 | 11.7 | NSO (2026a) |

*Source: National Statistics Office of Viet Nam (2026a), press release on 2025 socio-economic situation.*

*Note: Capital contributions and share purchases are the statistics office's closest measure of M&A; of which US$4.48 bn were share purchases with no new charter capital.*

**Takeaway:** Of US$38.42 bn registered in 2025, 81.7% was new projects or additional capital (greenfield/expansion).

### 6.5 What are foreign firms looking for?

The pattern points mainly to **efficiency-seeking** investment: foreign firms use Vietnam as a low-cost manufacturing and export base. This reading is Will's interpretation of the figures above.

- **An export platform:** manufacturing holds 61.5% of registered FDI capital (NSO, 2026c), and foreign-invested firms supplied 78.0% of Vietnam's goods exports in 2025 (NSO, 2026c). Firms come to produce for world markets, reaching them through the agreements in Section 7.
- **Regional supply chains:** the main investors are East Asian manufacturing economies (6.2), which suggests Vietnam is being built into regional production networks rather than served as a final market.
- **Some market-seeking:** real estate (15.0%) and wholesale and retail trade (2.4%) serve Vietnam's growing domestic demand (NSO, 2026c).
- **Infrastructure:** electricity, gas and steam take 8.1% (NSO, 2026c), reflecting the power needs of an industrializing economy.
- **Little resource-seeking:** extractives are not among the leading categories, unlike FDI patterns in commodity exporters.

### 6.6 Vietnam's outward FDI is tiny relative to GDP

Vietnam does invest abroad, but on a small scale. Its outward FDI stock was US$14.3 billion in 2025, about 2.8% of GDP, against an inward stock of US$269.5 billion (UNCTAD, 2026; World Bank, 2026).

![6.6 Vietnam's outward FDI is tiny relative to GDP](img/6_foreign_di_6_6_vietnam_s_outward_fdi_is_tiny_relative_to_gdp.png)

*Source: World Bank WDI, BM.KLT.DINV.WD.GD.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy*

### Outflows are small and volatile

Flows: US$1.55 bn in 2023, US$0.48 bn in 2024, US$0.68 bn in 2025 (UNCTAD, 2026; World Bank, 2026). Registered outward investment: valid outward projects totalled US$23.75 billion at the end of 2025, across 1,991 projects (NSO, 2026c). In 2025, Vietnamese investors registered US$1.36 billion of new and additional outward capital (NSO, 2026b).

### Outward FDI by destination: Laos leads with 26.2%

![Outward FDI by destination: Laos leads with 26.2%](img/6_foreign_di_outward_fdi_by_destination_laos_leads_with_26_2.png)

| Destination | Registered capital (US$ bn) | Share, % | Citation |
|---|---|---|---|
| Laos | 6.23 | 26.2 | NSO (2026c) |
| Cambodia | 2.94 | 12.4 | NSO (2026c) |
| Venezuela | 1.83 | 7.7 | NSO (2026c) |
| Russia | 1.64 | 6.9 | NSO (2026c) |
| Myanmar | 1.47 | 6.2 | NSO (2026c) |
| United States | 1.43 | 6.0 | NSO (2026c) |

*Source: National Statistics Office of Viet Nam (2026c), end-2025 valid outward projects.*

### Outward FDI by sector: Mining and quarrying leads with 29.8%

![Outward FDI by sector: Mining and quarrying leads with 29.8%](img/6_foreign_di_outward_fdi_by_sector_mining_and_quarrying_leads_with_29_8.png)

| Sector | Registered capital (US$ bn) | Share, % | Citation |
|---|---|---|---|
| Mining and quarrying | 7.08 | 29.8 | NSO (2026c) |
| Agriculture, forestry and fishing | 3.41 | 14.3 | NSO (2026c) |
| Information and communication | 2.9 | 12.2 | NSO (2026c) |
| Electricity, gas and steam | 2.27 | 9.5 | NSO (2026c) |
| Manufacturing | 1.86 | 7.8 | NSO (2026c) |
| Real estate | 1.06 | 4.4 | NSO (2026c) |

*Source: National Statistics Office of Viet Nam (2026c), end-2025 valid outward projects.*

### Is outward FDI a significant source of income?

Vietnamese firms invest mostly in neighbouring Laos and Cambodia and in resource sectors (mining, agriculture, energy), plus telecoms, the mirror image of the manufacturing-led FDI coming in. With outward stock under 3% of GDP, returns on outward FDI are not a significant source of national income. The IMF balance-of-payments primary-income series would size them, but it has not been pulled.


## 7. Trade Policy & Major Agreements

### 7.1 WTO member since 2007; simple average MFN applied tariff 9.5% (2024), peaks up to 135%

![7.1 WTO member since 2007; simple average MFN applied tariff 9.5% (2024), peaks up to 135%](img/7_trade_poli_7_1_wto_member_since_2007_simple_average_mfn_applied_tariff_.png)

| Measure | Value | Citation |
|---|---|---|
| WTO member since | 2007 | WTO (n.d.-d) |
| Binding coverage | 100% of lines | WTO (n.d.-c) |
| Simple average final bound | 11.7% | WTO (n.d.-c) |
| Simple average MFN applied (2024, HS 6-digit) | 9.5% | WTO (n.d.-c) |
| Trade-weighted MFN applied (2023) | 4.9% | WTO (n.d.-c) |
| Share of MFN duty-free lines (2024) | 36.1% | WTO (n.d.-c) |
| MFN average, national 8-digit level | 12.0% | WTO (2026a) |
| Agriculture / non-agriculture (8-digit) | 19% / 10.9% | WTO (2026a) |
| Tariff range | 1% to 135% (35 ad valorem rates) | WTO (2026a) |
| Tariff-rate quotas | 0.3% of lines (eggs, sugar cane, tobacco, salt) | WTO (2026a) |

*Source: WTO Tariff & Trade Data profile (n.d.-c, n.d.-d); WTO Trade Policy Review of Viet Nam (2026a).*

**Takeaway:** Peak tariffs fall on cigarettes, cane or beet sugar, cigars, worn clothing and textiles, unmanufactured tobacco, birds' eggs, motorcycles and certain motor vehicles (WTO, 2026a).

### Applied tariff trend, Vietnam vs peers

![Applied tariff trend, Vietnam vs peers](img/7_trade_poli_applied_tariff_trend_vietnam_vs_peers.png)

*Source: World Bank WDI, TM.TAX.MRCH.SM.AR.ZS; updated 2026-11-11; accessed 2026-12-06; saved copy*

*Note: WDI's applied rate includes preferential rates, so it is lower than the MFN average above.*

### 7.2 15 preferential trade agreements in force; 10 cover goods, services and investment

![7.2 15 preferential trade agreements in force; 10 cover goods, services and investment](img/7_trade_poli_7_2_15_preferential_trade_agreements_in_force_10_cover_goods.png)

| Agreement | Partners | In_force | Scope | Sources |
|---|---|---|---|---|
| AFTA/ATIGA (+ASEAN services and ACIA) | ASEAN | 1993 | Goods + services + investment | WTO (2021) |
| ACFTA | ASEAN–China | 2005 | Goods + services + investment | UNCTAD (n.d.-a); WTO (2021) |
| AJCEP | ASEAN–Japan | 2008 | Goods (with investment provisions) | UNCTAD (n.d.-a); WTO (2021) |
| VJEPA | Japan | 2009 | Goods + services + investment | UNCTAD (n.d.-a); WTO (2021) |
| AIFTA | ASEAN–India | 2010 | Goods (services + investment agreements 2015) | UNCTAD (n.d.-a); WTO (2021) |
| AKFTA | ASEAN–Korea | 2010 | Goods + services + investment | UNCTAD (n.d.-a); WTO (2021) |
| AANZFTA | ASEAN–Australia–NZ | 2010 | Goods + services + investment | UNCTAD (n.d.-a); WTO (2021) |
| VKFTA | South Korea | 2015 | Goods + services + investment | WTO (2021) |
| VN–EAEU FTA | Russia, Belarus, Armenia, Kazakhstan, Kyrgyzstan | 2016 | Goods + services + investment | WTO (2021) |
| AHKFTA | ASEAN–Hong Kong | 11 Jun 2019 | Goods + services (separate investment agreement) | WTO (2021) |
| CPTPP | Australia, Brunei, Canada, Chile, Japan, Malaysia, Mexico, NZ, Peru, Singapore, UK | 14 Jan 2019 | Goods + services + investment | WTO (2021) |
| EVFTA | EU-27 | 1 Aug 2020 | Goods + services; investment protection in separate EVIPA (not yet in force) | UNCTAD (n.d.-a); WTO (n.d.-a) |
| UKVFTA | United Kingdom | 1 Jan 2021 | Goods + services + investment | UNCTAD (n.d.-c); WTO (2024, 2026c) |
| RCEP | ASEAN + China, Japan, Korea, Australia, NZ | 1 Jan 2022 | Goods + services + investment | WTO (2026c) |
| VN–UAE CEPA | UAE | 3 Feb 2026 | Goods (with investment provisions) | UNCTAD (n.d.-b); WTO (2026c) |

*Source: WTO Trade Policy Reviews (2021, 2026c); WTO RTA database; UNCTAD IIA Navigator.*

*Note: Scope colour: goods only (amber), goods + services (navy), goods + services + investment (red).*

**Takeaway:** Most agreements since 2015 are deep (CPTPP, EVFTA, UKVFTA, RCEP); the newest is VN–UAE CEPA (3 Feb 2026).

### 7.3 Regional integration bloc: ASEAN is a free trade area

Vietnam belongs to **ASEAN**, which it joined in 1995, and has been in the ASEAN Free Trade Area since 1993 (WTO Center Vietnam, n.d.). In terms of integration stage, ASEAN is an **FTA**, distinct from a customs union or common market.

- **ASEAN Economic Community (AEC):** adds partial liberalization of services, investment and skilled-labor mobility with no common external tariff, stopping short of a customs union.
- **RCEP and CPTPP:** mega-regional FTAs (WTO Center Vietnam, n.d.).
- **Eurasian Economic Union:** Vietnam has an FTA with this customs union, in force since 2016, but is not a member (WTO Center Vietnam, n.d.).

### 7.4 SPS and TBT make up about three quarters of Vietnam's NTMs

**NTM counts:** Vietnam ranked fifth in ASEAN by total number of NTMs in 2020, based on UNCTAD TRAINS data (CARI ASEAN Research and Advocacy, 2020).

**Import licensing:** the 2026 TPR describes the regime as opaque, with WTO notifications on import licensing and quantitative restrictions pending for some time (WTO, 2026a). Imports of e-cigarettes and heated tobacco are banned (WTO, 2026a).

**Concerns raised by WTO members:** import licensing, border clearance and approval procedures, technical regulations, and SPS measures including food safety (WTO, 2026b).

**SPS and TBT trade concerns:** 3 new SPS concerns (facility listing and registration) and 11 new specific trade concerns in the TBT Committee were raised over the review period (WTO, 2026a).

![7.4 SPS and TBT make up about three quarters of Vietnam's NTMs](img/7_trade_poli_7_4_sps_and_tbt_make_up_about_three_quarters_of_vietnam_s_nt.png)

*Source: Vo, Nguyen & Tran (2016), in Ing, Fernandez de Cordoba & Cadot (eds.), Non-tariff measures in ASEAN (ERIA–UNCTAD), based on UNCTAD TRAINS.*

### 7.5 Vietnam has signed 67 BITs: about 51 in force

**United States:** there is no BIT; the relationship runs through the 2007 Trade and Investment Framework Agreement and the 2001 Bilateral Trade Agreement (UNCTAD, n.d.-b; USTR, 2025).

**EU:** the EU–Vietnam Investment Protection Agreement (EVIPA), signed in 2019, will replace member-state BITs but enters into force only after all 27 member states ratify it (European Commission, n.d.). Twenty member states ratified it (Sénat, 2026).

Investment chapters also sit inside CPTPP, RCEP, UKVFTA, VKFTA, VJEPA, the ASEAN Comprehensive Investment Agreement and the ASEAN+1 investment agreements, which UNCTAD counts as "treaties with investment provisions" (UNCTAD, n.d.-b).

**In force:** 51 · **Signed but not in force:** 11 · **Terminated:** 5

![7.5 Vietnam has signed 67 BITs: about 51 in force](img/7_trade_poli_7_5_vietnam_has_signed_67_bits_about_51_in_force.png)

| Region | Status | Partners | Citation |
|---|---|---|---|
| Asia | In force | China, Japan, South Korea, Singapore, Malaysia, Thailand, Philippines, Cambodia, Lao PDR, Mongolia, Sri Lanka, Taiwan, Kazakhstan, Uzbekistan | UNCTAD (n.d.-b) |
| EU and wider Europe | In force | Austria, Belgium-Luxembourg (BLEU), Bulgaria, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Italy, Latvia, Lithuania, Netherlands, Poland, Romania, Slovakia, Spain, Sweden, Switzerland, Iceland, United Kingdom, North Macedonia, Belarus, Russia, Ukraine, Türkiye | UNCTAD (n.d.-b) |
| Middle East and Africa | In force | Iran, Kuwait, Qatar, Egypt, Mozambique | UNCTAD (n.d.-b) |
| Americas | In force | Argentina, Cuba, Uruguay, Venezuela | UNCTAD (n.d.-b) |
| Terminated | Terminated | Indonesia (2016), Australia (2019), India, Finland (1996 BIT), Korea (1993 BIT) | UNCTAD (n.d.-b) |

*Source: UNCTAD International Investment Agreements Navigator: Viet Nam (n.d.-b).*

*Note: Partner lists by region sum to 51; UNCTAD's headline count is about 51.*

### 7.6 Industrial parks and economic zones are the main channel for manufacturing FDI

Manufacturing activity is concentrated primarily in industrial parks and economic zones (WTO, 2026c).

**Incentives:** zones and priority sectors include corporate income tax holidays or deductions, customs duty exemptions, preferential loans and credit guarantees, and land rental support (WTO, 2026a). The 2025 Law on Investment extended these to semiconductors, renewable energy and strategic technologies (WTO, 2026a).

| Indicator | Value | Citation |
|---|---|---|
| FDI inflows, 2024 (UNCTAD World Investment Report 2025) | $20.17 bn (2023: $18.5 bn) | UNCTAD (2025) |
| Registered / realized FDI, 2025 | $38.4 bn / $27.6 bn | NSO (2026a) |
| Manufacturing share of newly registered FDI, 2024 | 68% | WTO (2026c) |

*Sources: UNCTAD (2025); NSO (2026a); WTO (2026a, 2026c).*

### 7.7 The US tariff regime of 2 April 2025 is the main recent controversy

The most salient trade-policy issues of the last two years all relate to the United States tariff regime introduced on 2 April 2025. Timeline of the Vietnamese response:

| Date | Event | Citation |
|---|---|---|
| Oct 2025 | Framework for an Agreement on Reciprocal, Fair and Balanced Trade reached; negotiations still ongoing as of June 2026 | WTO (2026a, 2026c) |
| Jul 2025 | New US tariffs announced: 20% on Vietnamese goods from August, 40% on "transshipment" goods with very low domestic content | IMF (2025) |
| Apr 2025 | Vietnam hit with higher US tariffs | IMF (2025) |

*Sources: IMF (2025) Article IV; WTO (2026a, 2026c).*

### Capital controls, ownership limits and SOEs

- Foreign exchange is managed by the State Bank of Vietnam, with the đồng trading within a ±5% band around a central rate (IMF, 2025; WTO, 2026c).
- Foreign ownership in commercial banks is capped at 30% (WTO, 2026c), but the limit was adjusted for banks that take over weak lenders under compulsory transfers (WTO, 2026a).
- The State Bank has carried out compulsory transfers of four weak banks (SBV, 2025) and took over Saigon Commercial Bank (SCB) in 2022, which still needs a restructuring plan (IMF, 2025).
- **State-owned enterprises:** Vietnam had 843 SOEs with direct state capital in 2024, contributing about 29% of GDP in 2025 (WTO, 2026a). No SOE completed equitization under the 2022–2025 plan (WTO, 2026a).


## 8. Case Study: the US–Shrimp Anti-Dumping Disputes

### Distinctive episode: the US–Shrimp anti-dumping disputes at the WTO

Vietnam's distinctive WTO episode is its pair of disputes against US anti-dumping duties on frozen warmwater shrimp: **US – Shrimp (DS404)**, filed in 2010, and **US – Shrimp II (DS429)**, filed in 2012 (WTO, n.d.-b, n.d.-c). Vietnam was the complainant in both. It won key findings against the US "zeroing" method and against the single rate the US applies to Vietnam as a non-market economy (NME), and the two sides settled both cases in July 2016 (WTO, n.d.-b, n.d.-c).

### 8.1 Dispute context

- **DS404:** Vietnam challenged the US Department of Commerce's anti-dumping determinations on frozen warmwater shrimp. It targeted zeroing, limits on how many exporters were examined individually, the "all others" rate, and the Vietnam-wide entity rate (WTO, n.d.-b).
- **DS429:** Vietnam challenged later administrative reviews and the first five-year sunset review of the duties. It also challenged the US practice of applying an NME-wide entity rate, US refusals to revoke the duties for certain companies, and Section 129(c)(1) of the Uruguay Round Agreements Act (WTO, n.d.-c).
- **Third parties:** the EU, Japan, Korea, Mexico and Thailand reserved third-party rights in DS404, and China and India joined later (WTO, n.d.-b).

### 8.2 Timeline, 2010–2016

| Date | Event | Citation |
|---|---|---|
| 1 Feb 2010 | Vietnam requests consultations (DS404) | WTO (n.d.-b) |
| 18 May 2010 | DS404 panel established | WTO (n.d.-b) |
| 2 Sep 2011 | DS404 panel report adopted; the US is later given until 2 Jul 2012 to comply | WTO (n.d.-b) |
| 16 Feb 2012 | Vietnam requests consultations (DS429) | WTO (n.d.-c) |
| 17 Nov 2014 | DS429 panel report circulated; Vietnam appeals in January 2015 | WTO (n.d.-c) |
| 22 Apr 2015 | DS429 panel and Appellate Body reports adopted | WTO (n.d.-c) |
| 15 Dec 2015 | Arbitrator sets the US compliance deadline at 22 Jul 2016, later extended to 22 Aug 2016 | WTO (n.d.-c) |
| 18 Jul 2016 | Mutually agreed solution notified in both disputes | WTO (n.d.-b, n.d.-c) |

*Source: WTO dispute settlement case pages DS404 and DS429.*

### 8.3 Findings

- **Zeroing:** in DS404 the panel found US zeroing in two administrative reviews inconsistent with the Anti-Dumping Agreement, and simple zeroing in administrative reviews inconsistent as a methodology (WTO, n.d.-b). In DS429 zeroing in three reviews was again found inconsistent, but Vietnam's claim against zeroing "as such" failed after a 2012 change in the US method (WTO, n.d.-c).
- **Vietnam-wide (NME) entity rate:** the DS404 panel found the rate applied to the Vietnam-wide entity inconsistent with Articles 6.8 and 9.4 (WTO, n.d.-b). In DS429 the NME-wide entity rate practice itself was found inconsistent "as such" with Articles 6.10 and 9.2 (WTO, n.d.-c).
- **Sunset review:** the US breached Article 11.3 by relying on WTO-inconsistent margins when deciding to keep the duties (WTO, n.d.-c).
- **What Vietnam lost:** its claims on limiting the number of exporters examined (DS404) and on Section 129(c)(1), which the Appellate Body also rejected (WTO, n.d.-b, n.d.-c).

### 8.4 Exports kept growing under the duties: +113% from 2003 to 2019

![8.4 Exports kept growing under the duties: +113% from 2003 to 2019](img/8_case_study_8_4_exports_kept_growing_under_the_duties_113_from_2003_to_2.png)

*Source: World Bank WITS (UN Comtrade), Vietnam trade summaries 2003, 2005, 2007 and frozen shrimp exports by country 2019.*

*Note: Only the years reported in WITS country summaries are plotted; points are joined for readability.*

**Takeaway:** Vietnam's frozen shrimp exports rose from $921 m in 2003 to $1,965 m in 2019 (World Bank, n.d.-a, n.d.-e).

### The US frozen market became less important; prepared shrimp took over

![The US frozen market became less important; prepared shrimp took over](img/8_case_study_the_us_frozen_market_became_less_important_prepared_shrimp_t.png)

| Indicator | Value | Citation |
|---|---|---|
| Vietnam's frozen shrimp (HS 030613) exports, 2003 | $921 m | World Bank (n.d.-e) |
| Same, 2005 | $1129 m; Vietnam's third-largest HS 6-digit export | World Bank (n.d.-f) |
| Same, 2007 | $1372 m | World Bank (n.d.-g) |
| Same, 2019 | $1965 m; third-largest exporter worldwide, after India and Ecuador | World Bank (n.d.-a) |
| US frozen shrimp imports from Vietnam, 2023 | $283 m, 5.7% of $4.94 bn; fourth after India, Ecuador and Indonesia | World Bank (n.d.-b) |
| US prepared or preserved shrimp (HS 160520) imports from Vietnam, 2018 | $370 m, 23.6% of $1.56 bn; the largest supplier | World Bank (n.d.-c) |
| Vietnam's prepared or preserved shrimp exports, 2024 | $1.41 bn, of which $420 m to the US; the world's largest exporter (24.3%) | OEC (n.d.) |

*Source: World Bank WITS (n.d.-a to n.d.-g); Observatory of Economic Complexity (n.d.).*

**Takeaway:** By 2023 Vietnam supplied only 5.7% of US frozen shrimp imports, but it was the top US supplier of prepared shrimp in 2018 and the world's largest exporter of it in 2024 (OEC, n.d.).


## Data checks

| Section | Check | Expected (spec doc) | Data show | Status |
|---|---|---|---|---|
| 1.1 | Population | about 100 million | 101.6 m (2025) | matches |
| 1.1 | GNI per capita (Atlas) | $4,970 vs $4,636 threshold (FY2027) | US$4,970 (2025) | matches |
| 1.3 | HDI value and rank | 0.769 in 2025; 96 of 193 | HDR file not loaded | no data yet |
| 2.1 | Real GDP growth, latest | 8.02% in 2025 (NSO) | 8.02% (2025, WDI) | matches |
| 2.1 | GDP, latest | about US$514 bn in 2025 (NSO) | US$515 bn (2025, WDI) | matches |
| 2.2 | Poverty at $2.15 | about 44% (1992) to about 1% (2022) | 44.4% (1992) → 1.0% (2022) | matches |
| 2.2 | Gini | mid-0.30s (35–36) | 36.1 (2022) | matches |
| 2.3 | B-READY operational efficiency | 70.44; 16 of 101 | 70.44; computed 16 of 101 | matches |
| 2.3 | B-READY insolvency / market competition | 35.7 / 47.6 | 35.7 / 47.6 | matches |
| 2.5 | CPI 2025 | score 41; 81 of 182 | 41; computed 81 of 182 | matches |
| 2.6 | LPI 2023 | 3.3; 43 of 139 | 3.30 (2023); computed 49 of 182 | DIFFERS — use the data |
| 2.6 | LPI 2.0 rank | compute Vietnam's LPI 2.0 rank (one rank) | No overall score in LPI 2.0; ranked per core indicator instead (maritime connectivity 26 of 173) | DIFFERS — use the data |
| 3.1 | Trade openness | ~150–180%+ in recent years | 190% (2025) | matches |
| 3.2 | Goods surplus, services deficit | goods surplus; services deficit | goods +41.9 bn (2025); services -10.2 bn (2025) | matches |
| 3.4 | Top partner in top15_exports_2023.csv | United States | United States | matches |
| 3.4 | Top partner in top15_imports_2023.csv | China | China | matches |
| 3.3 | product_shares_vnm.csv 'share' column | share of each flow's total | the file divides by the sum of all 28 overlapping groups, so Mach & Elec shows 13%; over the 16 HS sections it is 47%. The app recomputes. | DIFFERS — use the data |
| 3.7 | Gravity sample | partners with GDP and distance | 24 of 43 partners have a distance in the file; distances are approximate | DIFFERS — use the data |
| 4.2 | Mach & elec RCA | gains | 1.54 → 1.95 | matches |
| 4.2 | Footwear / textiles RCA | still high even if delta is negative | footwear 9.21, textiles 3.4 | matches |
| 4.2 | Fuels RCA | loss | 0.34 → 0.05 | matches |
| 5.1 | Foreign content share 2022 | 48.5% (WTO TPR 2026) | 48.5% | matches |
| 5.2 | Participation 2022 | 60.2% (backward 48.5 + forward 11.7) | 60.0% (forward 11.5%) | matches |
| 5.4 | Most import-dependent industry 2024 | Electronics (C26) has the highest foreign content | Electrical equipment 55.1%; electronics 53.6% | DIFFERS — use the data |
| 6.1 | FDI inflows | about 4–5% of GDP since 2010; 4.3% in 2025 | 3.9–5.4% (2010–2025); latest 4.3% | matches |


## Data sources for sections 3 and 4: live WDI vs WITS files

Sections 3 and 4 combine live World Bank WDI series (refreshed every 24 hours) with the team's WITS (UN Comtrade-based) CSV files for partners, products, RCA and gravity, which are updated by hand.

**Section 3**

| Chart | Data | Series / file |
|---|---|---|
| 3.1 Trade openness (and openness vs population) | Live: World Bank WDI API (cached 24 h) | NE.TRD.GNFS.ZS, SP.POP.TOTL |
| 3.2 Trade balance, goods and services | Live: World Bank WDI API (cached 24 h) | BX/BM.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD |
| 3.2 Add-on: balance by partner | Team file: WITS (UN Comtrade-based) CSV | partner_trade_vnm.csv |
| 3.3 Product structure | Team file: WITS (UN Comtrade-based) CSV | product_shares_vnm.csv |
| 3.4 Top partners | Team file: WITS (UN Comtrade-based) CSV | top15_exports/imports_*.csv |
| 3.5 Partner concentration (HHI) | Team file: WITS (UN Comtrade-based) CSV | concentration_vnm.csv, partner_trade_vnm.csv |
| 3.6 Evolution of export composition | Live: World Bank WDI API (cached 24 h) | TX.VAL.MANF/FOOD/FUEL.ZS.UN, TX.VAL.TECH.MF.ZS |
| 3.7 Gravity | Team file: WITS (UN Comtrade-based) CSV + live WDI GDP | gravity_panel_vnm.csv, NY.GDP.MKTP.CD |

**Section 4**

| Chart | Data | Series / file |
|---|---|---|
| 4.1 RCA vs peers (heatmap) | Team file: WITS (UN Comtrade-based) CSV | rca_sectors_heatmap.csv |
| 4.2 RCA shift 2013→2022 | Team file: WITS (UN Comtrade-based) CSV | rca_dynamics_vnm_2013_2022.csv / rca_sectors_heatmap.csv |
| 4.3 Capital per worker, endowment scorecard | Team file: Penn World Table + WDI | endowments_pwt.csv, endowments_merged_2019.csv |
| 4.3 Natural resource rents | Live: World Bank WDI API (cached 24 h) | NY.GDP.TOTL.RT.ZS |
| 4.4 Heckscher–Ohlin test (stage of processing) | Team file: WITS (UN Comtrade-based) CSV | ho_style_product_shares_vnm.csv |

ASEAN ranks are shown out of all 11 members; members with no data that year are named next to the rank and do not count ahead of Vietnam.


## Sources and references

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
| OECD TiVA 2026 | Value added, GVC participation | data-explorer.oecd.org (not stats.oecd.org) |
| UNCTAD-Eora | GVC cross-check | worldmrio.com |
| National Statistics Office of Viet Nam | Latest GDP | nso.gov.vn/en |

## Sections 1, 2, 5 (Anjali): references

- Feenstra, R. C., Inklaar, R., & Timmer, M. P. (2015). The next generation of the Penn World Table. American Economic Review, 105(10), 3150–3182. Data: PWT 11.0. https://www.rug.nl/ggdc/productivity/pwt/
- World Bank. (2026). World Bank country and lending groups (FY2027 classification). https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups
- Johnson, R. C., & Noguera, G. (2012). Accounting for intermediates: Production sharing and trade in value added. Journal of International Economics, 86(2), 224–236.
- National Statistics Office of Viet Nam. (2026, January). Socio-economic situation in the fourth quarter and 2025. https://www.nso.gov.vn/en/data-and-statistics/2026/01/socio-economic-situation-in-the-fourth-quarter-and-2025/
- OECD. (2025). OECD Economic Surveys: Viet Nam 2025. https://www.oecd.org/en/publications/oecd-economic-surveys-viet-nam-2025_fb37254b-en.html
- OECD. (2026). Trade in Value Added (TiVA), 2026 edition. OECD Data Explorer. https://data-explorer.oecd.org/
- Transparency International. (2026). Corruption Perceptions Index 2025. https://www.transparency.org/en/cpi/2025
- UNDP. (2026). Human Development Report 2026 (statistical annex and composite indices time series). https://hdr.undp.org/content/human-development-report-2026 ; data: https://hdr.undp.org/data-center/documentation-and-downloads
- World Bank. (2023). Connecting to Compete 2023 (Logistics Performance Index). https://lpi.worldbank.org/report
- World Bank. (2025). Business Ready 2025 (report and economy data, incl. Viet Nam). https://www.worldbank.org/en/businessready
- World Bank. (2025, June 5). June 2025 update to global poverty lines. https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines
- World Bank. (2025). Worldwide Governance Indicators, 2025 revision. https://www.worldbank.org/en/publication/worldwide-governance-indicators
- World Bank. (n.d.). Poverty and Inequality Platform. https://pip.worldbank.org/
- World Trade Organization. (2026). Trade policy review: Viet Nam, Secretariat report summary (WT/TPR/S/490). https://www.wto.org/english/news_e/news_docs/S490_sum.pdf

## Sections 6, 7, 8 (Will): references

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
