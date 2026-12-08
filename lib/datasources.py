"""Which charts in sections 3 and 4 use live World Bank data and which use the team's WITS files."""
LIVE = "Live: World Bank WDI API (cached 24 h)"
WITS = "Team file: WITS (UN Comtrade-based) CSV"

SECTIONS = {
    "3": [
        ("3.1 Trade openness (and openness vs population)", LIVE, "NE.TRD.GNFS.ZS, SP.POP.TOTL"),
        ("3.2 Trade balance, goods and services", LIVE, "BX/BM.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD"),
        ("3.2 Add-on: balance by partner", WITS, "partner_trade_vnm.csv"),
        ("3.3 Product structure", WITS, "product_shares_vnm.csv"),
        ("3.4 Top partners", WITS, "top15_exports/imports_*.csv"),
        ("3.5 Partner concentration (HHI)", WITS, "concentration_vnm.csv, partner_trade_vnm.csv"),
        ("3.6 Evolution of export composition", LIVE, "TX.VAL.MANF/FOOD/FUEL.ZS.UN, TX.VAL.TECH.MF.ZS"),
        ("3.7 Gravity", WITS + " + live WDI GDP", "gravity_panel_vnm.csv, NY.GDP.MKTP.CD"),
    ],
    "4": [
        ("4.1 RCA vs peers (heatmap)", WITS, "rca_sectors_heatmap.csv"),
        ("4.2 RCA shift 2013→2022", WITS, "rca_dynamics_vnm_2013_2022.csv / rca_sectors_heatmap.csv"),
        ("4.3 Capital per worker, endowment scorecard", "Team file: Penn World Table + WDI", "endowments_pwt.csv, endowments_merged_2019.csv"),
        ("4.3 Natural resource rents", LIVE, "NY.GDP.TOTL.RT.ZS"),
        ("4.4 Heckscher–Ohlin test (stage of processing)", WITS, "ho_style_product_shares_vnm.csv"),
    ],
}


def table(section: str):
    import pandas as pd
    return pd.DataFrame(SECTIONS[section], columns=["Chart", "Data", "Series / file"])


def sidebar_note(section: str) -> str:
    live = [c.split(" ")[0] for c, d, _ in SECTIONS[section] if d.startswith("Live")]
    wits = [c.split(" ")[0] for c, d, _ in SECTIONS[section] if "WITS" in d]
    u = lambda xs: ", ".join(dict.fromkeys(xs)) or "none"
    return (f"**Data on this page.** Live World Bank WDI API (refreshed every 24 h): {u(live)}. "
            f"Team WITS CSV files (updated by hand): {u(wits)}. Details under Sources & methods.")
