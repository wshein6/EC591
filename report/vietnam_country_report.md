# Vietnam: Trade and FDI Country Profile
EC 591 Country Team Project · generated 2026-12-07 from the app's data

App link: <add Streamlit Cloud URL>

> **DRAFT:** 45 live series came from saved copies, and 11 parts are waiting for data, so some ranks cover only the economies in the saved copy. Re-run this script where the World Bank/IMF/OECD APIs are reachable before submitting.


## 1. Country Profile

### 1.1 Vietnam at a glance

| Fact | Value |
|---|---|
| Capital | Hanoi |
| Largest city | Ho Chi Minh City |
| Area | n/a |
| Population | 100,987,686 (2024) |
| Urban population | n/a |
| Official language | Vietnamese |
| Political system | One-party socialist republic led by the Communist Party of Vietnam |
| Provinces and cities | 34 (since the July 2025 merger, down from 63) |
| Currency | Vietnamese đồng (VND) |
| Income group (World Bank) | n/a |
| GNI per capita, Atlas method | n/a |

*Source: World Bank WDI (AG.SRF.TOTL.K2, SP.POP.TOTL, SP.URB.TOTL.IN.ZS, NY.GNP.PCAP.CD) and country classifications, live; text facts: WTO Trade Policy Review of Viet Nam 2026, CIA World Factbook, National Assembly Resolution 202/2025/QH15. saved copy from the team's WDI pull (wdi_long.csv)*

*Note: Income group comes live from the World Bank classification (FY2027 classifies Vietnam as upper-middle income from 1 July 2026).*

**Takeaway:** Population 101.0 million (2024). 

### Vietnam in Southeast Asia

*Map: Plotly/Natural Earth national boundaries.*

*Note: National outlines only: boundary files still show the old 63 provinces.*

### 1.2 Historical trajectory

> **Data pending:** No GDP per capita series available.

### 1.3 Human Development Index

> **Data pending:** Needs the UNDP HDR 2026 composite indices time series (data/raw/hdr_composite.csv). Run `python pipeline/fetch_hdr.py`, or download it from hdr.undp.org/data-center/documentation-and-downloads.


## 2. Macroeconomic Indicators, Business Climate, Governance and Institutions

### 2.1 GDP: US$476 bn in 2024

**GDP:** 476 bn (2024) · **Global rank:** 4 of 7 · **ASEAN rank:** 3 of 5

![2.1 GDP: US$476 bn in 2024](img/2_macroecono_2_1_gdp_us_476_bn_in_2024.png)

*Source: World Bank WDI, NY.GDP.MKTP.CD; saved copy from the team's WDI pull (wdi_long.csv). Ranks computed by the team.*

**Takeaway:** Vietnam ranks 4 of 7 economies on GDP (2024).

### 2.1 GDP per capita: US$4,717 in 2024

**GDP per capita:** 4,717 (2024) · **Global rank:** 5 of 7 · **ASEAN rank:** 4 of 5

![2.1 GDP per capita: US$4,717 in 2024](img/2_macroecono_2_1_gdp_per_capita_us_4_717_in_2024.png)

*Source: World Bank WDI, NY.GDP.PCAP.CD; saved copy from the team's WDI pull (wdi_long.csv). Ranks computed by the team.*

**Takeaway:** GDP per capita is still below Thailand, Malaysia, Indonesia.

### Real GDP growth

![Real GDP growth](img/2_macroecono_real_gdp_growth.png)

*Source: World Bank WDI, NY.GDP.MKTP.KD.ZG; saved copy; IMF World Economic Outlook, DataMapper NGDP_RPCH, Source: IMF, NGDP_RPCH*

*Note: Hatched bars are IMF figures for years without WDI data. Latest official estimate from the National Statistics Office: 2025 GDP about US$514 bn, growth 8.02%, GDP per capita US$5,026.*

### 2.2 Poverty

> **Data pending:** Poverty data unavailable (PIP API failed and no saved copy).

### 2.3 B-READY 2025 pillar scores

> **Data pending:** Needs the World Bank B-READY 2025 data download (no API). Please upload it to data/raw/ as `bready_2025.csv` with columns `iso3, economy, pillar, topic, score` (pillar = Regulatory Framework / Public Services / Operational Efficiency; topic blank for pillar averages). Source: worldbank.org/en/businessready.

### 2.4 Governance (WGI)

> **Data pending:** WGI 2025 revision unavailable from the World Bank API.

### 2.5 Corruption Perceptions Index

> **Data pending:** Needs Transparency International's CPI 2025 full results (Excel). Upload it to data/raw/ and run `python pipeline/fetch_cpi.py data/raw/<file>.xlsx` to build data/processed/cpi.csv. Source: transparency.org/en/cpi/2025.

### 2.6 LPI

> **Data pending:** No LPI data from the World Bank API.

### 2.7 Scorecard: Vietnam's rankings and what they mean for trade and FDI

| Index | Value | Global rank (computed) | Published rank | ASEAN rank | Implication for trade and investment |
|---|---|---|---|---|---|
| HDI |  | n/a | 96 / 193 | n/a | Educated, healthy workforce for its income level |
| B-READY: operational efficiency |  | n/a | 16 / 101 | n/a | Easy to set up and run export plants |
| WGI: Rule of Law |  | n/a |  | n/a | Weak contract enforcement for local suppliers |
| WGI: Political Stability |  | n/a |  | n/a | Predictable environment for long-term FDI |
| CPI |  | n/a | 81 / 182 | n/a | Informal costs, licensing risk |
| LPI |  | n/a | 43 / 139 | n/a | Good port connections for exporting |

*Ranks computed by the team from each source's latest data (global = economies with data; ASEAN = of the 11 members with data). Published ranks: UNDP HDR 2026, B-READY 2025, TI CPI 2025, LPI 2023.*

*Note: Where computed and published ranks differ, the Data checks page lists the difference (usually ties or economies missing from one release).*

**Takeaway:** Vietnam's institutions rank lower than its human capital and logistics: stability and fast administration attract export FDI, while legal protection and corruption remain the weak points.


## 3. Openness & Trade Patterns

### 3.1 Vietnam trades 174% of its GDP, ranking 1 of 7 economies

**Vietnam openness:** 173.9% (2024) · **Change since 2003:** +49.6 pp · **Global rank:** 1 of 7 · **ASEAN rank:** 1 of 5

![3.1 Vietnam trades 174% of its GDP, ranking 1 of 7 economies](img/3_openness_t_3_1_vietnam_trades_174_of_its_gdp_ranking_1_of_7_economies.png)

*Source: World Bank WDI, NE.TRD.GNFS.ZS; saved copy from the team's WDI pull (wdi_long.csv). Ranking computed by the team.*

*Note: Openness = (exports + imports of goods and services) / GDP. Ratios above 100% are common for processing-trade economies because gross trade counts imported inputs twice. Ranks use all economies with data in 2024.*

**Takeaway:** Vietnam's trade was 174% of GDP in 2024, up from 124% in 2003, higher than Thailand, Malaysia, Indonesia and the East Asia & Pacific average (58%).

### Add-on: Vietnam is far more open than its population size predicts

![Add-on: Vietnam is far more open than its population size predicts](img/3_openness_t_add_on_vietnam_is_far_more_open_than_its_population_size_pre.png)

*Source: World Bank WDI, NE.TRD.GNFS.ZS; saved copy from the team's WDI pull (wdi_long.csv); World Bank WDI, SP.POP.TOTL; saved copy from the team's WDI pull (wdi_long.csv)*

*Note: 2024, 7 economies. Large countries trade less relative to GDP, so openness is compared with the fitted line.*

**Takeaway:** Vietnam sits 2.0× above the openness predicted for its population.

### 3.2 Goods surplus of US$43 bn in 2024; services deficit

![3.2 Goods surplus of US$43 bn in 2024; services deficit](img/3_openness_t_3_2_goods_surplus_of_us_43_bn_in_2024_services_deficit.png)

*Source: World Bank WDI, BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, NY.GDP.MKTP.CD; saved copy from the team's WDI pull (wdi_long.csv)*

*Note: Balance-of-payments basis (IMF BPM6), not customs data, so values differ from GSO/customs totals.*

**Takeaway:** Vietnam ran a goods surplus of US$43.4 bn in 2024 (surplus in 10 of the last 10 years) and a services deficit of US$10.6 bn in 2024.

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

*Source: World Bank WDI, TX.VAL.MANF.ZS.UN, TX.VAL.FOOD.ZS.UN, TX.VAL.FUEL.ZS.UN, TX.VAL.TECH.MF.ZS, BX.GSR.NFSV.CD, BX.GSR.MRCH.CD; saved copy from the team's WDI pull (wdi_long.csv)*

*Note: 'High-tech' is a product label (share of manufactured exports): it may reflect assembly of imported components, not domestic technology content. Services share uses BoP values.*

**Takeaway:** Vietnam: manufactures 53% → 85% (2003–2023); food 23% → 9% (2003–2023); fuels 21% → 1% (2003–2023); high-tech 9% → 44% (2008–2023); services 14% → 6%.

### 3.7 Exports rise with partner GDP (slope 0.64)

![3.7 Exports rise with partner GDP (slope 0.64)](img/3_openness_t_3_7_exports_rise_with_partner_gdp_slope_0_64.png)

*Source: WITS (UN Comtrade-based) bilateral exports; partner GDP from World Bank WDI NY.GDP.MKTP.CD (file value where WDI missing); distances from gravity_panel_vnm.csv (approximate, capital-to-capital).*

*Note: Illustrative bivariate fit on 27 partners, 2023 — not the Lab I PPML structural gravity.*

**Takeaway:** A 1% larger partner GDP goes with 0.64% higher Vietnamese exports.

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

**Takeaway:** Vietnam had RCA > 1 in 6 sectors in 2013 and 5 in 2022: specialization narrowed.

### 4.3 Vietnam has 9% of US capital per worker (2019)

![4.3 Vietnam has 9% of US capital per worker (2019)](img/4_trade_spec_4_3_vietnam_has_9_of_us_capital_per_worker_2019.png)

*Source: Penn World Table (rnna / emp), endowments_pwt.csv; ratio to US computed by the team.*

*Note: Capital stock at constant 2017 national prices (rnna) divided by persons engaged (emp).*

**Takeaway:** Vietnam's K/L ratio is 9% of the US level — the lowest of the group: labor-abundant.

### Resource rents fell from 14% of GDP (2008) to 2.5% (2021)

![Resource rents fell from 14% of GDP (2008) to 2.5% (2021)](img/4_trade_spec_resource_rents_fell_from_14_of_gdp_2008_to_2_5_2021.png)

*Source: World Bank WDI, NY.GDP.TOTL.RT.ZS; saved copy from the team's WDI pull (wdi_long.csv)*

*Note: Each economy's last non-missing year is used for the ASEAN rank. WDI rents series end earlier than most indicators.*

**Takeaway:** Vietnam ranks 3 of 5 ASEAN members with data on resource rents (2.5% of GDP, 2021).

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

### 5.1 Value-added vs gross exports

> **Data pending:** Needs the OECD TiVA 2025 extract (data/processed/tiva.csv). Run `python pipeline/fetch_tiva.py` where the internet is available, or download from data-explorer.oecd.org (not stats.oecd.org, offline since July 2024) and save with columns `iso3, year, measure, industry, value`.

### 5.2 GVC participation

> **Data pending:** Needs the OECD TiVA 2025 extract (data/processed/tiva.csv). Run `python pipeline/fetch_tiva.py` where the internet is available, or download from data-explorer.oecd.org (not stats.oecd.org, offline since July 2024) and save with columns `iso3, year, measure, industry, value`.

### 5.3 Upstream or downstream?

> **Data pending:** Needs the OECD TiVA 2025 extract (data/processed/tiva.csv). Run `python pipeline/fetch_tiva.py` where the internet is available, or download from data-explorer.oecd.org (not stats.oecd.org, offline since July 2024) and save with columns `iso3, year, measure, industry, value`.

### Vietnam imports intermediates and exports consumer and capital goods

![Vietnam imports intermediates and exports consumer and capital goods](img/5_position_i_vietnam_imports_intermediates_and_exports_consumer_and_capit.png)

*Source: WITS (UN Comtrade-based), UNCTAD stage-of-processing groups, product_shares_vnm.csv.*

*Note: Shares computed over the four end-use groups.*

**Takeaway:** Intermediates are 27% of imports but 13% of exports; consumer + capital goods are 80% of exports.

### 5.4 Which sectors are most integrated?

> **Data pending:** Needs the OECD TiVA 2025 extract (data/processed/tiva.csv). Run `python pipeline/fetch_tiva.py` where the internet is available, or download from data-explorer.oecd.org (not stats.oecd.org, offline since July 2024) and save with columns `iso3, year, measure, industry, value`.


## 6. Foreign Direct Investment

### Overview

FDI inflows have run at roughly 4–5% of GDP every year since 2010 and reached US$20.35 billion in 2025 (UNCTAD, 2026; World Bank, 2026). The inward stock was US$269.5 billion in 2025, about half of GDP, while Vietnam's own outward stock was only US$14.3 billion (UNCTAD, 2026).

**FDI inflows, 2025:** US$20.35 bn · **Inward FDI stock, 2025:** US$269.5 bn · **Outward FDI stock, 2025:** US$14.3 bn

*Source: UNCTAD World Investment Report 2026 annex tables; World Bank WDI.*

### 6.1 FDI inflows have held at about 4–5% of GDP since 2010

**Latest:** 4.2% of GDP (2024) · **Average since 2010:** 4.6% · **Global rank:** 1 of 7 · **ASEAN rank:** 1 of 5

![6.1 FDI inflows have held at about 4–5% of GDP since 2010](img/6_foreign_di_6_1_fdi_inflows_have_held_at_about_4_5_of_gdp_since_2010.png)

*Source: World Bank WDI, BX.KLT.DINV.CD.WD / NY.GDP.MKTP.CD, computed by the team; saved copy from the team's WDI pull (wdi_long.csv). Will's original series: UNCTAD (2016, 2026) inflows divided by World Bank (2026) GDP.*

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


## 9. Case Study: the US–Shrimp Anti-Dumping Disputes

### Distinctive episode: the US–Shrimp anti-dumping disputes at the WTO

Vietnam's distinctive WTO episode is its pair of disputes against US anti-dumping duties on frozen warmwater shrimp: **US – Shrimp (DS404)**, filed in 2010, and **US – Shrimp II (DS429)**, filed in 2012 (WTO, n.d.-b, n.d.-c). Vietnam was the complainant in both. It won key findings against the US "zeroing" method and against the single rate the US applies to Vietnam as a non-market economy (NME), and the two sides settled both cases in July 2016 (WTO, n.d.-b, n.d.-c).

### 9.1 Dispute context

- **DS404:** Vietnam challenged the US Department of Commerce's anti-dumping determinations on frozen warmwater shrimp. It targeted zeroing, limits on how many exporters were examined individually, the "all others" rate, and the Vietnam-wide entity rate (WTO, n.d.-b).
- **DS429:** Vietnam challenged later administrative reviews and the first five-year sunset review of the duties. It also challenged the US practice of applying an NME-wide entity rate, US refusals to revoke the duties for certain companies, and Section 129(c)(1) of the Uruguay Round Agreements Act (WTO, n.d.-c).
- **Third parties:** the EU, Japan, Korea, Mexico and Thailand reserved third-party rights in DS404, and China and India joined later (WTO, n.d.-b).

### 9.2 Timeline, 2010–2016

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

### 9.3 Findings

- **Zeroing:** in DS404 the panel found US zeroing in two administrative reviews inconsistent with the Anti-Dumping Agreement, and simple zeroing in administrative reviews inconsistent as a methodology (WTO, n.d.-b). In DS429 zeroing in three reviews was again found inconsistent, but Vietnam's claim against zeroing "as such" failed after a 2012 change in the US method (WTO, n.d.-c).
- **Vietnam-wide (NME) entity rate:** the DS404 panel found the rate applied to the Vietnam-wide entity inconsistent with Articles 6.8 and 9.4 (WTO, n.d.-b). In DS429 the NME-wide entity rate practice itself was found inconsistent "as such" with Articles 6.10 and 9.2 (WTO, n.d.-c).
- **Sunset review:** the US breached Article 11.3 by relying on WTO-inconsistent margins when deciding to keep the duties (WTO, n.d.-c).
- **What Vietnam lost:** its claims on limiting the number of exporters examined (DS404) and on Section 129(c)(1), which the Appellate Body also rejected (WTO, n.d.-b, n.d.-c).

### 9.4 Exports kept growing under the duties: +113% from 2003 to 2019

![9.4 Exports kept growing under the duties: +113% from 2003 to 2019](img/9_case_study_9_4_exports_kept_growing_under_the_duties_113_from_2003_to_2.png)

*Source: World Bank WITS (UN Comtrade), Vietnam trade summaries 2003, 2005, 2007 and frozen shrimp exports by country 2019.*

*Note: Only the years reported in WITS country summaries are plotted; points are joined for readability.*

**Takeaway:** Vietnam's frozen shrimp exports rose from $921 m in 2003 to $1,965 m in 2019 (World Bank, n.d.-a, n.d.-e).

### The US frozen market became less important; prepared shrimp took over

![The US frozen market became less important; prepared shrimp took over](img/9_case_study_the_us_frozen_market_became_less_important_prepared_shrimp_t.png)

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
| 1.1 | Population | about 100 million | 101.0 m (2024) | matches |
| 1.1 | GNI per capita (Atlas) | $4,970 vs $4,636 threshold (FY2027) | n/a | no data yet |
| 1.3 | HDI value and rank | 0.769 in 2025; 96 of 193 | HDR file not loaded | no data yet |
| 2.1 | Real GDP growth, latest | 8.02% in 2025 (NSO) | n/a | no data yet |
| 2.1 | GDP, latest | about US$514 bn in 2025 (NSO) | US$476 bn (2024, WDI) | no data yet |
| 2.2 | Poverty at $2.15 | about 44% (1992) to about 1% (2022) | PIP not loaded | no data yet |
| 2.2 | Gini | mid-0.30s (35–36) | n/a | no data yet |
| 2.5 | CPI 2025 | score 41; 81 of 182 | CPI file not loaded | no data yet |
| 2.6 | LPI 2023 | 3.3; 43 of 139 | n/a | no data yet |
| 3.1 | Trade openness | ~150–180%+ in recent years | 174% (2024) | matches |
| 3.2 | Goods surplus, services deficit | goods surplus; services deficit | goods +43.4 bn (2024); services -10.6 bn (2024) | matches |
| 3.4 | Top partner in top15_exports_2023.csv | United States | United States | matches |
| 3.4 | Top partner in top15_imports_2023.csv | China | China | matches |
| 3.3 | product_shares_vnm.csv 'share' column | share of each flow's total | the file divides by the sum of all 28 overlapping groups, so Mach & Elec shows 13%; over the 16 HS sections it is 47%. The app recomputes. | DIFFERS — use the data |
| 3.7 | Gravity sample | partners with GDP and distance | 24 of 43 partners have a distance in the file; distances are approximate | DIFFERS — use the data |
| 4.2 | Mach & elec RCA | gains | 1.54 → 1.95 | matches |
| 4.2 | Footwear / textiles RCA | still high even if delta is negative | footwear 9.21, textiles 3.4 | matches |
| 4.2 | Fuels RCA | loss | 0.34 → 0.05 | matches |
| 5.1–5.2 | Foreign content / participation | 48.5% FVA, 60.2% participation (2022) | TiVA file not loaded | no data yet |
| 6.1 | FDI inflows | about 4–5% of GDP since 2010; 4.3% in 2025 | 3.9–5.4% (2010–2024); latest 4.2% | matches |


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
